// Local preview of dist/: node src/serve.mjs [port]
import { createServer } from "node:http";
import { createReadStream, readFileSync, statSync, watch } from "node:fs";
import { extname, join, normalize, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const dist = join(dirname(fileURLToPath(import.meta.url)), "..", "dist");
const port = Number(process.argv[2] || process.env.PORT || 4420);
const types = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".json": "application/json",
  ".webp": "image/webp",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".svg": "image/svg+xml",
  ".mp4": "video/mp4",
  ".pdf": "application/pdf",
  ".txt": "text/plain; charset=utf-8",
  ".xml": "application/xml",
};

// live reload: every rebuild of dist/ reloads open tabs
const clients = new Set();
let t;
try {
  watch(dist, { recursive: true }, () => {
    clearTimeout(t);
    t = setTimeout(() => clients.forEach((c) => c.write("data: reload\n\n")), 400);
  });
} catch {}
const LIVE = '<script>new EventSource("/__live").onmessage=()=>location.reload()</script>';

createServer((req, res) => {
  if (req.url === "/__live") {
    res.writeHead(200, { "Content-Type": "text/event-stream", "Cache-Control": "no-cache", Connection: "keep-alive" });
    res.write(": hi\n\n");
    clients.add(res);
    req.on("close", () => clients.delete(res));
    return;
  }
  let p = decodeURIComponent(new URL(req.url, "http://x").pathname);
  if (p.endsWith("/")) p += "index.html";
  const file = normalize(join(dist, p));
  if (!file.startsWith(dist)) return res.writeHead(403).end();
  let st;
  try {
    st = statSync(file);
    if (st.isDirectory()) return res.writeHead(301, { Location: p + "/" }).end();
  } catch {
    return res.writeHead(404, { "Content-Type": "text/plain" }).end("Not found");
  }
  const type = types[extname(file)] || "application/octet-stream";
  const range = req.headers.range;
  if (range && type === "video/mp4") {
    const [a, b] = range.replace("bytes=", "").split("-");
    const start = Number(a);
    const end = b ? Number(b) : st.size - 1;
    res.writeHead(206, {
      "Content-Type": type,
      "Content-Range": `bytes ${start}-${end}/${st.size}`,
      "Accept-Ranges": "bytes",
      "Content-Length": end - start + 1,
    });
    return createReadStream(file, { start, end }).pipe(res);
  }
  if (type.startsWith("text/html")) {
    const html = readFileSync(file, "utf8").replace("</body>", LIVE + "</body>");
    return res.writeHead(200, { "Content-Type": type, "Cache-Control": "no-cache" }).end(html);
  }
  res.writeHead(200, { "Content-Type": type, "Content-Length": st.size, "Cache-Control": "no-cache" });
  createReadStream(file).pipe(res);
}).listen(port, () => console.log(`http://localhost:${port}`));
