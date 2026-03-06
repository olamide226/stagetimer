# StagePresenter Web Application

A modern Next.js 16 application for real-time stage timer and run-of-show management.

## Tech Stack

- **Framework**: Next.js 16 (App Router)
- **React**: 19.x
- **TypeScript**: 5.x
- **Package Manager**: Yarn 4 (Berry)
- **Styling**: Tailwind CSS 3.x
- **UI Components**: Radix UI primitives
- **State Management**: Zustand
- **Form Handling**: React Hook Form + Zod
- **Icons**: Lucide React
- **Linting**: ESLint 9.x

## Getting Started

### Prerequisites

- Node.js 18.x or higher

- Yarn 4.x (Berry)

### Installation

```bash

yarn install
```

### Development

```bash

yarn dev
```

Open [http://localhost:3000](http://localhost:3000) to view the application.

### Build

```bash

yarn build
```

### Production

```bash

yarn start
```

## Project Structure

```
web/
├── src/
│   ├── app/              # Next.js 16 App Router
│   │   ├── layout.tsx    # Root layout
│   │   ├── page.tsx      # Home page
│   │   ├── loading.tsx   # Loading UI
│   │   ├── error.tsx     # Error boundary
│   │   └── not-found.tsx # 404 page
│   ├── components/       # React components
│   ├── lib/             # Utility functions
│   ├── types/           # TypeScript types
│   ├── hooks/           # Custom React hooks
│   └── middleware.ts    # Next.js middleware
├── public/              # Static assets
└── package.json
```

## Features

### Next.js 16 App Router

- **Server Components**: Default server-side rendering for optimal performance
- **Client Components**: Marked with 'use client' for interactivity
- **Streaming**: Built-in loading states with Suspense
- **Error Handling**: Error boundaries for graceful error recovery
- **Metadata API**: SEO-friendly metadata configuration

### Performance Optimizations

- **Font Optimization**: Automatic font loading with next/font
- **Image Optimization**: Built-in image optimization with next/image
- **Code Splitting**: Automatic route-based code splitting
- **Caching**: Intelligent caching strategies

### Security

- **Security Headers**: Configured via middleware
- **CSP**: Content Security Policy ready
- **HTTPS**: Strict Transport Security enabled

### Developer Experience

- **TypeScript**: Full type safety
- **ESLint**: Code quality enforcement
- **Hot Reload**: Fast refresh during development
- **Path Aliases**: Clean imports with @ prefix

## Environment Variables

Create a `.env.local` file:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000/ws
```

## Scripts







- `yarn dev` - Start development server
- `yarn build` - Build for production
- `yarn start` - Start production server
- `yarn lint` - Run ESLint
- `yarn lint:fix` - Fix ESLint issues
- `yarn type-check` - Run TypeScript compiler check

## Best Practices

### Component Organization

- Use Server Components by default
- Add 'use client' only when needed (hooks, event handlers, browser APIs)
- Keep components small and focused
- Follow Atomic Design principles

### Data Fetching

- Use async Server Components for data fetching
- Implement proper loading states
- Handle errors with error boundaries
- Use React Suspense for streaming

### Styling

- Use Tailwind CSS utility classes
- Follow the design system color palette
- Maintain responsive design
- Use CSS variables for theming

### Type Safety

- Define types for all props and state
- Use Zod for runtime validation
- Avoid `any` type
- Leverage TypeScript strict mode

## Contributing

Please follow the coding standards and best practices outlined in this README.

## License

MIT
