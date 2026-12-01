# syntax=docker/dockerfile:1

# ==========================================
# Stage 1: Build React application
# ==========================================

FROM node:24-bookworm-slim AS builder

WORKDIR /app

COPY package.json package-lock.json ./

RUN --mount=type=cache,target=/root/.npm \
    npm ci

COPY . .

RUN npm run build


# ==========================================
# Stage 2: Nginx runtime
# ==========================================

FROM nginx:stable-alpine AS runtime

RUN rm -f /etc/nginx/conf.d/default.conf

COPY --from=builder \
    /app/dist /usr/share/nginx/html

COPY nginx.conf.template \
    /etc/nginx/templates/default.conf.template

COPY validate-env.sh \
    /docker-entrypoint.d/15-validate-env.sh

RUN chmod +x \
    /docker-entrypoint.d/15-validate-env.sh

ENV BACKEND_URL=http://backend:8081 \
    NGINX_LISTEN=8080 \
    NGINX_ENVSUBST_FILTER="^(BACKEND_URL|DEMO_API_KEY|NGINX_LISTEN)$"

EXPOSE 8080

CMD ["nginx", "-g", "daemon off;"]