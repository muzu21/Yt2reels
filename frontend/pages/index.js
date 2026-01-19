import Layout from "../components/Layout";

export default function Home() {
  return (
    <Layout>
      <div className="grid gap-8 lg:grid-cols-[2fr_1fr]">
        <section className="rounded-3xl border border-slate-800 bg-slate-900/60 p-8 shadow-xl">
          <h1 className="text-3xl font-semibold text-white">
            Turn long YouTube videos into viral Instagram Reels.
          </h1>
          <p className="mt-3 text-sm text-slate-300">
            Paste a YouTube link, choose your reel settings, and get AI estimated viral clips with
            hooks, captions, and content packs.
          </p>
          <div className="mt-6 space-y-4">
            <div>
              <label className="text-xs uppercase tracking-widest text-slate-400">YouTube Link</label>
              <input
                className="mt-2 w-full rounded-xl border border-slate-700 bg-slate-950/80 px-4 py-3 text-sm text-white"
                placeholder="https://www.youtube.com/watch?v=..."
              />
            </div>
            <div className="grid gap-4 md:grid-cols-2">
              <div>
                <label className="text-xs uppercase tracking-widest text-slate-400">Reel Duration</label>
                <select className="mt-2 w-full rounded-xl border border-slate-700 bg-slate-950/80 px-4 py-3 text-sm text-white">
                  <option>15s</option>
                  <option>30s</option>
                  <option>60s</option>
                </select>
              </div>
              <div>
                <label className="text-xs uppercase tracking-widest text-slate-400">Number of Reels</label>
                <select className="mt-2 w-full rounded-xl border border-slate-700 bg-slate-950/80 px-4 py-3 text-sm text-white">
                  <option>5</option>
                  <option>10</option>
                  <option>20</option>
                </select>
              </div>
              <div>
                <label className="text-xs uppercase tracking-widest text-slate-400">Caption Style</label>
                <select className="mt-2 w-full rounded-xl border border-slate-700 bg-slate-950/80 px-4 py-3 text-sm text-white">
                  <option>White + shadow</option>
                  <option>Highlighted words</option>
                  <option>Emojis off</option>
                </select>
              </div>
              <div>
                <label className="text-xs uppercase tracking-widest text-slate-400">Language</label>
                <select className="mt-2 w-full rounded-xl border border-slate-700 bg-slate-950/80 px-4 py-3 text-sm text-white">
                  <option>Auto detect</option>
                  <option>English</option>
                  <option>Spanish</option>
                </select>
              </div>
              <div className="md:col-span-2">
                <label className="text-xs uppercase tracking-widest text-slate-400">Watermark</label>
                <input
                  className="mt-2 w-full rounded-xl border border-slate-700 bg-slate-950/80 px-4 py-3 text-sm text-white"
                  placeholder="@yourhandle"
                />
              </div>
            </div>
            <div className="flex items-center justify-between rounded-2xl border border-slate-800 bg-slate-950/70 p-4 text-xs text-slate-300">
              <span>Output format</span>
              <span className="rounded-full bg-slate-800 px-3 py-1 text-[11px]">9:16 vertical</span>
            </div>
            <button className="w-full rounded-2xl bg-emerald-400 py-3 text-sm font-semibold text-slate-900">
              Generate Viral Reels
            </button>
          </div>
        </section>
        <aside className="space-y-6">
          <div className="rounded-3xl border border-slate-800 bg-slate-900/60 p-6">
            <h2 className="text-lg font-semibold">Viral Moments Detector</h2>
            <ul className="mt-3 space-y-2 text-sm text-slate-300">
              <li>✅ Hook lines & punchy openers</li>
              <li>✅ Emotional spikes and energy</li>
              <li>✅ Tips, facts, and story peaks</li>
              <li>✅ Q&A or problem/solution moments</li>
            </ul>
          </div>
          <div className="rounded-3xl border border-slate-800 bg-slate-900/60 p-6">
            <h2 className="text-lg font-semibold">What you get</h2>
            <p className="mt-3 text-sm text-slate-300">
              5-20 reels with auto captions, hooks, SEO titles, hashtags, and CTA lines. Labeled as AI
              Estimated Viral Moments.
            </p>
          </div>
        </aside>
      </div>
    </Layout>
  );
}
