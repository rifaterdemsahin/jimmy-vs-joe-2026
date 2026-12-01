FROM node:22-alpine

WORKDIR /app

ENV NODE_ENV=production
ENV PORT=8080
ENV HOST=0.0.0.0

COPY package.json server.js ./
COPY scripts ./scripts
COPY public ./public
COPY viral-explainer-skill ./viral-explainer-skill

EXPOSE 8080

CMD ["node", "server.js"]
