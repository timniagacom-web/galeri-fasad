/// <reference types="vite/client" />

/** true hanya pada build internal (tanpa proteksi gambar). */
declare const __GF_INTERNAL__: boolean;

declare module 'virtual:gambar-manifest' {
  const manifest: Record<string, { full: string; thumb: string; w: number; tw: number }>;
  export default manifest;
}

/** Prompt sumber per GF-ID — hanya terisi pada build internal/SaaS, kosong di publik. */
declare module 'virtual:prompt-sumber' {
  const prompt: Record<string, string>;
  export default prompt;
}
