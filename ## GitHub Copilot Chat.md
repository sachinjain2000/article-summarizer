## GitHub Copilot Chat

- Extension Version: 0.22.4 (prod)
- VS Code: vscode/1.95.3
- OS: Mac

## Network

User Settings:
```json
  "github.copilot.advanced": {
    "debug.useElectronFetcher": true,
    "debug.useNodeFetcher": false
  }
```

Connecting to https://api.github.com:
- DNS ipv4 Lookup: 140.82.116.5 (35 ms)
- DNS ipv6 Lookup: 64:ff9b::8c52:7405 (17 ms)
- Electron Fetcher (configured): HTTP 200 (125 ms)
- Node Fetcher: HTTP 200 (86 ms)
- Helix Fetcher: HTTP 200 (307 ms)

Connecting to https://api.individual.githubcopilot.com/_ping:
- DNS ipv4 Lookup: 140.82.114.22 (18 ms)
- DNS ipv6 Lookup: 64:ff9b::8c52:7216 (18 ms)
- Electron Fetcher (configured): HTTP 200 (233 ms)
- Node Fetcher: HTTP 200 (256 ms)
- Helix Fetcher: HTTP 200 (253 ms)

## Documentation

In corporate networks: [Troubleshooting firewall settings for GitHub Copilot](https://docs.github.com/en/copilot/troubleshooting-github-copilot/troubleshooting-firewall-settings-for-github-copilot).