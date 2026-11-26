import type { Metadata } from 'next';
import Link from 'next/link';
import './globals.css';

export const metadata: Metadata = {
  title: 'Clearview Retail Bank | Complaints AI Workbench',
  description: 'Agentic AI Transformation for Customer Complaints Management',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-slate-50 text-slate-900 flex flex-col font-sans">
        {/* Top Navbar */}
        <header className="bg-slate-900 text-white border-b border-slate-800 sticky top-0 z-50">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="bg-sky-500 text-white font-bold px-2.5 py-1 rounded text-sm tracking-wide">
                CB
              </div>
              <div>
                <span className="font-semibold text-base text-white tracking-tight">CLEARVIEW RETAIL BANK</span>
                <span className="text-xs text-sky-400 block font-mono">Agentic Complaints Workbench (MVP)</span>
              </div>
            </div>

            <nav className="flex space-x-2 text-sm font-medium">
              <Link
                href="/"
                className="px-3 py-2 rounded-md hover:bg-slate-800 transition text-slate-200 hover:text-white"
              >
                Dashboard
              </Link>
              <Link
                href="/intake"
                className="px-3 py-2 rounded-md hover:bg-slate-800 transition text-slate-200 hover:text-white"
              >
                Intake & Run
              </Link>
              <Link
                href="/review"
                className="px-3 py-2 rounded-md bg-amber-500/10 text-amber-400 border border-amber-500/30 hover:bg-amber-500/20 transition flex items-center space-x-1.5"
              >
                <span>Review Queue</span>
              </Link>
            </nav>
          </div>
        </header>

        {/* Main Content Area */}
        <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-8">
          {children}
        </main>

        {/* Global Footer */}
        <footer className="bg-white border-t border-slate-200 py-4 text-center text-xs text-slate-500">
          Clearview Retail Bank Complaints MVP &bull; 4-Agent Autonomous Pipeline &bull; Capstone Demonstration
        </footer>
      </body>
    </html>
  );
}
