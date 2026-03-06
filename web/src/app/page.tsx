import Link from "next/link";

export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <div className="text-center">
        <h1 className="text-4xl font-bold mb-4">StagePresenter</h1>
        <p className="text-xl text-muted-foreground mb-8">
          Real-time stage timer and run-of-show management
        </p>
        <div className="flex gap-4 justify-center">
          <Link
            href="/control"
            className="px-6 py-3 bg-primary text-primary-foreground rounded-lg hover:opacity-90 transition-opacity"
          >
            Control Panel
          </Link>
          <Link
            href="/viewer"
            className="px-6 py-3 bg-secondary text-secondary-foreground rounded-lg hover:opacity-90 transition-opacity"
          >
            Viewer Display
          </Link>
        </div>
      </div>
    </main>
  );
}
