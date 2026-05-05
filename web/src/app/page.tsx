import Link from "next/link";

export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <div className="text-center">
        <h1 className="text-4xl font-bold mb-4">StagePresenter</h1>
        <p className="text-xl text-gray-600 mb-8">
          Real-time stage timer and run-of-show management
        </p>
        <div className="flex gap-4 justify-center mb-8">
          <Link
            href="/login"
            className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-500 transition-colors"
          >
            Sign In
          </Link>
          <Link
            href="/register"
            className="px-6 py-3 bg-gray-200 text-gray-900 rounded-lg hover:bg-gray-300 transition-colors"
          >
            Create Account
          </Link>
        </div>
        <div className="mt-8 pt-8 border-t border-gray-200">
          <p className="text-sm text-gray-500 mb-4">Quick Access (Demo)</p>
          <div className="flex gap-4 justify-center">
            <Link
              href="/control"
              className="px-4 py-2 text-sm bg-gray-100 text-gray-700 rounded hover:bg-gray-200 transition-colors"
            >
              Control Panel
            </Link>
            <Link
              href="/viewer"
              className="px-4 py-2 text-sm bg-gray-100 text-gray-700 rounded hover:bg-gray-200 transition-colors"
            >
              Viewer Display
            </Link>
          </div>
        </div>
      </div>
    </main>
  );
}
