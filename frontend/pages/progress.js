import Layout from "../components/Layout";

export default function Progress() {
  return (
    <Layout>
      <div className="rounded-3xl border border-slate-800 bg-slate-900/60 p-10">
        <h1 className="text-2xl font-semibold">Processing your video</h1>
        <p className="mt-2 text-sm text-slate-300">
          Downloading YouTube video, transcribing audio, scoring AI estimated viral moments, and
          rendering reels.
        </p>
        <div className="mt-8">
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span>Overall progress</span>
            <span>48%</span>
          </div>
          <div className="mt-3 h-3 w-full rounded-full bg-slate-800">
            <div className="h-3 w-[48%] rounded-full bg-emerald-400"></div>
          </div>
        </div>
        <div className="mt-8 grid gap-4 text-sm text-slate-300 md:grid-cols-2">
          <div className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
            <p className="text-xs uppercase tracking-widest text-slate-500">Step 1</p>
            <p className="mt-2">Downloading YouTube video (yt-dlp)</p>
          </div>
          <div className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
            <p className="text-xs uppercase tracking-widest text-slate-500">Step 2</p>
            <p className="mt-2">Transcribing with faster-whisper</p>
          </div>
          <div className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
            <p className="text-xs uppercase tracking-widest text-slate-500">Step 3</p>
            <p className="mt-2">AI scoring viral moments</p>
          </div>
          <div className="rounded-2xl border border-slate-800 bg-slate-950/70 p-4">
            <p className="text-xs uppercase tracking-widest text-slate-500">Step 4</p>
            <p className="mt-2">Rendering reels + captions</p>
          </div>
        </div>
      </div>
    </Layout>
  );
}
