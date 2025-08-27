import { defineVitestProject } from '@nuxt/test-utils/config'
import { defineConfig } from 'vitest/config'

export default defineConfig({
  test: {
    projects: [
      // E2E-style tests hitting Nuxt dev server
      {
        test: {
          name: 'e2e',
          include: ['test/e2e/*.{test,spec}.ts'],
          environment: 'node',
        },
      },
      // Nuxt runtime-aware tests (SFC rendering, #imports, etc.)
      await defineVitestProject({
        test: {
          name: 'nuxt',
          include: ['test/unit/*.{test,spec}.ts'],
          environment: 'nuxt',
          environmentOptions: {
            nuxt: {
              domEnvironment: 'jsdom',
            },
          },
        },
      }),
    ],
    coverage: {
      provider: 'v8',
      reporter: ['text', 'lcov'],
      reportsDirectory: './coverage',
      all: true,
      include: ['app/app.vue'],
      exclude: [
        '**/*.d.ts',
        '**/node_modules/**',
        '**/.nuxt/**',
        '**/test/**',
        '**/public/**',
        '**/app/assets/**',
      ],
      lines: 90,
      functions: 90,
      branches: 90,
      statements: 90,
    },
  },
})
