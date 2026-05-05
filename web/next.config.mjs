/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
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
  // Enable static export for offline mode support
  // Uncomment when ready to deploy as static files
  // output: 'export',
};

export default nextConfig;
