# Yarn 4 (Berry) Setup Guide

This project uses **Yarn 4 (Berry)** as the package manager for better performance, security, and developer experience.

## Why Yarn over npm?

✅ **Faster**: Parallel installation and better caching
✅ **More Reliable**: Deterministic installs with lockfile
✅ **Smaller**: Efficient dependency resolution
✅ **Modern**: Plug'n'Play (PnP) support, workspace protocols
✅ **Better DX**: Interactive upgrade tools, constraints

## Installation

### 1. Enable Corepack (Recommended)

Node.js 16.10+ includes Corepack, which manages package managers:

```bash
corepack enable
```

That's it! The `packageManager` field in `package.json` will automatically use Yarn 4.1.0.

### 2. Manual Installation (Alternative)

If Corepack is not available:

```bash
npm install -g yarn
yarn set version 4.1.0
```

## Getting Started

### Install Dependencies

```bash
yarn install
```

### Run Development Server

```bash
yarn dev
```

### Build for Production

```bash
yarn build
```

## Yarn 4 Features

### Interactive Upgrade Tool

Upgrade dependencies interactively:

```bash
yarn upgrade-interactive
```

### Add Dependencies

```bash
# Production dependency
yarn add package-name

# Dev dependency
yarn add -D package-name

# Specific version
yarn add package-name@1.2.3
```

### Remove Dependencies

```bash
yarn remove package-name
```

### Check for Outdated Packages

```bash
yarn outdated
```

### Deduplicate Dependencies

```bash
yarn dedupe
```

## Configuration

### .yarnrc.yml

Yarn 4 configuration file with settings:

- **nodeLinker**: Uses `node-modules` for compatibility
- **compressionLevel**: Mixed compression for optimal size
- **networkTimeout**: Extended timeout for reliability
- **plugins**: Interactive tools plugin

### Lockfile

The `yarn.lock` file ensures deterministic installs. **Always commit this file**.

## Troubleshooting

### Clear Cache

```bash
yarn cache clean
```

### Rebuild Dependencies

```bash
rm -rf node_modules
rm yarn.lock
yarn install
```

### Check Yarn Version

```bash
yarn --version
```

Should output: `4.1.0`

### Update Yarn

```bash
yarn set version stable
```

## Migration from npm

If you have an existing `package-lock.json`:

```bash
# Remove npm artifacts
rm package-lock.json
rm -rf node_modules

# Install with Yarn
yarn install
```

## CI/CD Integration

### GitHub Actions

```yaml
- name: Enable Corepack
  run: corepack enable

- name: Install dependencies
  run: yarn install --immutable
```

### Docker

```dockerfile
# Enable Corepack
RUN corepack enable

# Install dependencies
COPY package.json yarn.lock .yarnrc.yml ./
RUN yarn install --immutable
```

## Best Practices

1. **Always use `yarn install --immutable` in CI** - Ensures lockfile isn't modified
2. **Commit `.yarn/releases`** - Ensures consistent Yarn version across team
3. **Use `yarn dlx` instead of `npx`** - Yarn's equivalent for running packages
4. **Keep Yarn updated** - Run `yarn set version stable` periodically
5. **Use workspaces** - For monorepo setups (if needed in future)

## Resources

- [Yarn 4 Documentation](https://yarnpkg.com/)
- [Migration Guide](https://yarnpkg.com/getting-started/migration)
- [Corepack Documentation](https://nodejs.org/api/corepack.html)

## Commands Cheat Sheet

| Task | npm | Yarn 4 |
|------|-----|--------|
| Install dependencies | `npm install` | `yarn install` |
| Add dependency | `npm install pkg` | `yarn add pkg` |
| Add dev dependency | `npm install -D pkg` | `yarn add -D pkg` |
| Remove dependency | `npm uninstall pkg` | `yarn remove pkg` |
| Update dependencies | `npm update` | `yarn up` |
| Run script | `npm run script` | `yarn script` |
| Execute package | `npx pkg` | `yarn dlx pkg` |
| Clean cache | `npm cache clean` | `yarn cache clean` |

---

**Note**: This project is configured to use Yarn 4. Please do not use npm to avoid lockfile conflicts.
