// https://v3.nuxtjs.org/docs/directory-structure/nuxt.config
import process from 'node:process'

export default defineNuxtConfig({
  modules: [
    '@nuxtjs/device',
    '@nuxt/icon',
    '@nuxt/eslint',
    '@vueuse/nuxt',
    '@unocss/nuxt',
    '@pinia/nuxt',
    '@element-plus/nuxt',
    '@nuxt/test-utils/module',
    '@nuxtjs/color-mode',
    '@nuxt-alt/proxy',
  ],

  devtools: {
    enabled: true,

    timeline: {
      enabled: true,
    },
  },

  app: {
    // head
    head: {
      title: 'Full stack frontend',
      meta: [
        { name: 'viewport', content: 'width=device-width, initial-scale=1' },
        {
          name: 'description',
          content: 'Full stack frontend',
        },
      ],
      link: [{ rel: 'icon', type: 'image/x-icon', href: '/favicon.ico' }],
    },
  },
  // css
  css: ['@unocss/reset/tailwind.css', '~/assets/scss/index.scss'],

  // colorMode
  colorMode: {
    classSuffix: '',
  },
  routeRules: {
    '/api/v1/**': { cors: true, proxy: `${process.env.BASE_URL}/api/v1/**` },
  },

  experimental: {
    // when using generate, payload js assets included in sw precache manifest
    // but missing on offline, disabling extraction it until fixed
    payloadExtraction: false,
    renderJsonPayloads: true,
    typedPages: true,
  },

  compatibilityDate: '2025-08-14',

  nitro: {
    esbuild: {
      options: {
        target: 'esnext',
      },
    },
  },

  vite: {
    css: {
      preprocessorOptions: {
        scss: {
          additionalData: `@use "@/assets/scss/element/index.scss" as element;`,
        },
      },
    },
  },

  elementPlus: {
    icon: 'ElIcon',
    importStyle: 'scss',
    themes: ['dark'],
  },
  eslint: {
    config: {
      stylistic: true,
      standalone: false,
    },
  },
  proxy: {
    debug: false,
    experimental: {
      listener: true,
    },
    proxies: {
      '/websocket': {
        target: `${process.env.BASE_URL}/api/v1/`,
        ws: true,
        preserveHeaderKeyCase: true,
        secure: false,
        changeHost: true,
      },
    },
  },

  // vueuse
  vueuse: {
    ssrHandlers: true,
  },
})
