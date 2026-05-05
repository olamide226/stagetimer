import type { Metadata } from "next";
import { Inter } from "next/font/google";
import type { ReactNode } from "react";
import { AuthProvider } from "@/contexts/AuthContext";
import "./globals.css";

const inter = Inter({
  subsets: ["latin"],
  display: "swap",
  variable: "--font-inter",
});

export const metadata: Metadata = {
  title: {
    default: "StagePresenter",
    template: "%s | StagePresenter",
  },
  description: "Real-time stage timer and run-of-show management platform",
  keywords: [
    "stage timer",
    "event management",
    "run-of-show",
    "livestream",
    "church",
    "conference",
  ],
  authors: [{ name: "StagePresenter Team" }],
  creator: "StagePresenter",
  openGraph: {
    type: "website",
    locale: "en_US",
    url: "https://stagepresenter.com",
    title: "StagePresenter",
    description: "Real-time stage timer and run-of-show management platform",
    siteName: "StagePresenter",
  },
  twitter: {
    card: "summary_large_image",
    title: "StagePresenter",
    description: "Real-time stage timer and run-of-show management platform",
  },
  robots: {
    index: true,
    follow: true,
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: ReactNode;
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={`${inter.variable} font-sans antialiased`}>
        <AuthProvider>{children}</AuthProvider>
      </body>
    </html>
  );
}
