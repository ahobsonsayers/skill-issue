# jobs-api

A small service that accepts job submissions and queues them for workers.

## Install

```bash
npm install -g jobs-api
```

## Run

```bash
jobs-api serve --port 8080
```

## Development

Clone the repo and use Node 20.

```bash
npm test
```

Before opening a pull request, run `npm run lint`.

To release, push a tag matching `v*` and CI publishes the package.
