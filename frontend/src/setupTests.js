import '@testing-library/jest-dom/vitest'
import { cleanup } from '@testing-library/react'
import { afterEach, vi } from 'vitest'

globalThis.fetch = vi.fn(async () => ({
  ok: true,
  status: 200,
  json: async () => [],
}))

afterEach(() => {
  cleanup()
})

// jsdom tidak punya matchMedia; beberapa pustaka UI (mis. antd) membutuhkannya.
if (!window.matchMedia) {
  window.matchMedia = (query) => ({
    matches: false,
    media: query,
    onchange: null,
    addListener() {},
    removeListener() {},
    addEventListener() {},
    removeEventListener() {},
    dispatchEvent: () => false,
  })
}
