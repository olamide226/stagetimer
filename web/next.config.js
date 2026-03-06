/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // Output standalone for Docker production builds
  output: 'standalone',
  // swcMinify is now default in Next.js 16
  experimental: {
    // Enable React 19 features
    ppr: false, // Partial Prerendering - can enable when stable
  },
  // Improved image optimization defaults
  images: {
    formats: ['image/avif', 'image/webp'],
  },
  eslint: {
    dirs: ['src'],
  },
};

module.exports = nextConfig;
