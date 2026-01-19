export default function Layout({ children }) {
  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-950 via-slate-900 to-slate-950">
      <header className="border-b border-slate-800">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-6 py-5">
          <div>
            <p className="text-xl font-semibold">ReelViral AI</p>
            <p className="text-xs uppercase tracking-widest text-emerald-400">
              AI Estimated Viral Moments
            </p>
          </div>
          <button className="rounded-full bg-emerald-400 px-4 py-2 text-xs font-semibold text-slate-900">
            Launch Demo
          </button>
        </div>
      </header>
      <main className="mx-auto max-w-6xl px-6 py-10">{children}</main>
    </div>
  );
}
