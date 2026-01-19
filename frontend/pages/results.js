import Layout from "../components/Layout";

const clips = [
  {
    id: 1,
    title: "AI Estimated Viral Moment #1",
    score: 9.2,
    reason: "Hook + energy spike",
    hook: "Listen, this is the biggest mistake creators make.",
    hashtags: "#reels #viral #creator #ai #content"
  },
  {
    id: 2,
    title: "AI Estimated Viral Moment #2",
    score: 8.7,
    reason: "Value + curiosity",
    hook: "Here is the secret to making your hooks pop.",
    hashtags: "#reels #viral #hook #instagram"
  }
];

export default function Results() {
  return (
    <Layout>
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold">Your ReelViral Results</h1>
          <p className="text-sm text-slate-400">AI Estimated Viral Moments from your video.</p>
        </div>
        <button className="rounded-2xl border border-slate-700 px-4 py-2 text-sm text-slate-200">
          Export All Content Packs
        </button>
      </div>
      <div className="mt-8 grid gap-6 lg:grid-cols-2">
        {clips.map((clip) => (
          <div key={clip.id} className="rounded-3xl border border-slate-800 bg-slate-900/60 p-6">
            <div className="aspect-[9/16] w-full rounded-2xl bg-slate-800"></div>
            <div className="mt-4 flex items-center justify-between">
              <h2 className="text-lg font-semibold">{clip.title}</h2>
              <span className="rounded-full bg-emerald-400/20 px-3 py-1 text-xs text-emerald-300">
                Score {clip.score}
              </span>
            </div>
            <p className="mt-2 text-sm text-slate-300">{clip.reason}</p>
            <p className="mt-3 text-sm text-slate-200">Hook: {clip.hook}</p>
            <p className="mt-2 text-xs text-slate-400">{clip.hashtags}</p>
            <div className="mt-4 grid gap-2 text-xs text-slate-300 md:grid-cols-2">
              <button className="rounded-xl border border-slate-700 px-3 py-2">Download MP4</button>
              <button className="rounded-xl border border-slate-700 px-3 py-2">Download SRT</button>
              <button className="rounded-xl border border-slate-700 px-3 py-2">Edit Clip</button>
              <button className="rounded-xl bg-emerald-400 px-3 py-2 text-slate-900">
                Export Content Pack
              </button>
            </div>
          </div>
        ))}
      </div>
    </Layout>
  );
}
