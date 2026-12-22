// Helpers for visuals that show real pictures (Image Models and Multimodal Models sections).

/**
 * Turn pixels into a picture address the `image` primitive can show.
 * get(x, y) returns a grey value or [r, g, b], each from 0 to 1.
 */
export function pixelsToHref(w, h, get) {
  const pad = (4 - ((w * 3) % 4)) % 4;
  const size = 54 + (w * 3 + pad) * h;
  const b = new Uint8Array(size);
  const v = new DataView(b.buffer);
  b[0] = 0x42;
  b[1] = 0x4d;
  v.setUint32(2, size, true);
  v.setUint32(10, 54, true);
  v.setUint32(14, 40, true);
  v.setInt32(18, w, true);
  v.setInt32(22, h, true);
  v.setUint16(26, 1, true);
  v.setUint16(28, 24, true);
  const byte = (x) => Math.max(0, Math.min(255, Math.round(x * 255)));
  let at = 54;
  for (let y = h - 1; y >= 0; y--) {
    for (let x = 0; x < w; x++) {
      const p = get(x, y);
      const [r, g, bl] = Array.isArray(p) ? p : [p, p, p];
      b[at++] = byte(bl);
      b[at++] = byte(g);
      b[at++] = byte(r);
    }
    at += pad;
  }
  let s = "";
  for (let i = 0; i < b.length; i += 8192) s += String.fromCharCode(...b.subarray(i, i + 8192));
  return `data:image/bmp;base64,${btoa(s)}`;
}

/** An image primitive showing a whole picture of w × h pixels at (x, y), drawn `size` wide. */
export const picture = (id, href, natural, x, y, size, extra = {}) => ({
  k: "image", id, href, natural, x, y, w: size, h: (size * natural[1]) / natural[0], ...extra,
});

const GLYPHS = {
  A: "01110100011000111111100011000110001", C: "01111100001000010000100001000001111", D: "11110100011000110001100011000111110",
  E: "11111100001000011110100001000011111", F: "11111100001000011110100001000010000", G: "01111100001000010011100011000101111",
  H: "10001100011000111111100011000110001", I: "11111001000010000100001000010011111", L: "10000100001000010000100001000011111",
  M: "10001110111010110001100011000110001", N: "10001110011010110011100011000110001", O: "01110100011000110001100011000101110",
  P: "11110100011000111110100001000010000", R: "11110100011000111110101001001010001", S: "01111100001000001110000010000111110",
  T: "11111001000010000100001000010000100", U: "10001100011000110001100011000101110", V: "10001100011000110001100010101000100",
  W: "10001100011000110001101011101110001", Y: "10001100010101000100001000010000100", K: "10001100101010011000101001001010001",
  B: "11110100011000111110100011000111110", 4: "00010001100101010010111110001000010", 5: "11111100001111000001000011000101110",
  0: "01110100011001110101110011000101110", 1: "00100011000010000100001000010001110", 8: "01110100011000101110100011000101110",
  "%": "11001110010001000100010001001110011", " ": "0".repeat(35),
};
/** True where a 5 × 7 letter of `text`, starting at (x0, y0) with 6 pixels per letter, has ink. */
export function inkAt(text, x, y, x0, y0, scale = 1) {
  const gx = Math.floor((x - x0) / scale);
  const gy = Math.floor((y - y0) / scale);
  if (gx < 0 || gy < 0 || gy > 6) return false;
  const glyph = GLYPHS[text[Math.floor(gx / 6)]];
  return Boolean(glyph) && gx % 6 < 5 && glyph[gy * 5 + (gx % 6)] === "1";
}
