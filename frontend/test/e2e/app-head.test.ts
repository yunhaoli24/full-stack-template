import { $fetch, setup } from '@nuxt/test-utils/e2e'
import { describe, expect, it } from 'vitest'

// Spin up a Nuxt dev server for E2E-style SSR testing
await setup({})

describe('app head & SSR', () => {
  it('renders title and core head tags', async () => {
    const html = await $fetch('/')
    expect(html).toContain('<title>Full stack frontend</title>')
    expect(html).toMatch(/<meta name="viewport" content="width=device-width, initial-scale=1"/)
    expect(html).toMatch(/<link rel="icon"/)
  })
})
