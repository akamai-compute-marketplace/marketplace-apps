# Rakazo

Rakazo is an open-source app for running a team of AI bots on your own server.
Create bots for tasks such as researching a question, organizing work, or
processing messages. Give each bot its own instructions and connect a model
provider from the app after creating your account. Rakazo supports web,
desktop, and mobile clients, so you can return to the same conversations
across devices. The One-Click App installs the web interface, API, worker,
PostgreSQL, and the supervisor for optional bot computers. The deployment
generates its own service secrets and keeps the web interface on localhost
for initial setup. An SSH tunnel lets you finish signup before configuring
a public HTTPS address.

- Version: v0.16.0
- License: [Apache 2.0](https://github.com/elie222/rakazo/blob/v0.16.0/LICENSE)
- Distribution: Ubuntu 24.04 LTS
- Recommended instance: 2 vCPUs and 4 GB RAM. Allow more memory for concurrent bot computers.
- Support: [Rakazo GitHub issues](https://github.com/elie222/rakazo/issues)
- Deployment and credentials: [Deployment guide](DOCUMENTATION.md)
- Brand colors: `#242424` and `#000000`. White and monochrome vector artwork are in `assets.zip`.
