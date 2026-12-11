import { fileURLToPath, URL } from "node:url"

import { defineConfig, loadEnv } from "vite"
import react from "@vitejs/plugin-react"
import tailwindcss from "@tailwindcss/vite"


export default defineConfig(({ mode, command, isPreview }) => {

    const frontendDir = fileURLToPath(
        new URL("./", import.meta.url)
    )

    const rootDir = fileURLToPath(
        new URL("../", import.meta.url)
    )

    const frontendEnv = loadEnv(
        mode,
        frontendDir,
        "API_PROXY_TARGET"
    )

    const backendEnv = loadEnv(
        mode,
        rootDir,
        "DEMO_API_KEY"
    )

    const backendUrl =
        frontendEnv.API_PROXY_TARGET ||
        "http://127.0.0.1:8081"

    const demoApiKey = backendEnv.DEMO_API_KEY

    const isDevelopment =
        command === "serve" && !isPreview

    if (isDevelopment && !demoApiKey) {

        throw new Error(
            "DEMO_API_KEY is missing from the root .env"
        )
    }

    return {

        plugins: [

            react(),

            tailwindcss(),

            {
                name: "staypilot-local-api-guard",

                configureServer(server) {

                    server.middlewares.use(
                        (req, res, next) => {

                            if (!req.url?.startsWith("/api/")) {
                                return next()
                            }

                            const allowedHosts = [
                                "localhost:5173",
                                "127.0.0.1:5173"
                            ]

                            const host = req.headers.host || ""

                            const origin = req.headers.origin

                            const client =
                                req.headers["x-staypilot-client"]

                            if (
                                !allowedHosts.includes(host) ||
                                (origin && origin !== `http://${host}`) ||
                                client !== "web"
                            ) {

                                res.statusCode = 403

                                res.end("Forbidden")

                                return
                            }

                            next()
                        }
                    )
                }
            }
        ],

        resolve: {
            alias: {
                "@": fileURLToPath(
                    new URL("./src", import.meta.url)
                )
            }
        },

        server: {

            host: "127.0.0.1",

            port: 5173,

            strictPort: true,

            cors: false,

            proxy: isDevelopment ? {

                "^/api/v1/(?:chat(?:/confirm)?|voice/session|guests/me(?:/preferences)?|reservations|service-requests)$": {

                    target: backendUrl,

                    changeOrigin: true,

                    timeout: 180000,

                    proxyTimeout: 180000,

                    headers: {
                        "X-API-Key": demoApiKey
                    }
                }

            } : undefined
        },

        preview: {
            host: "127.0.0.1",
            proxy: {}
        }
    }
})
