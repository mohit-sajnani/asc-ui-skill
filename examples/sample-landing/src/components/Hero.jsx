export default function Hero() {
  return (
    <section className="min-h-screen grid grid-cols-[55fr_45fr] gap-12 items-center px-6 py-24">
      <div className="hero-text">
        <span className="badge">NEW v2.0 is live →</span>
        <h1 className="text-6xl font-bold">Build faster, ship smarter.</h1>
        <p className="text-lg text-gray-600">
          One workspace for planning, building and launching your product.
        </p>
        <div className="flex gap-3">
          <a href="/signup" className="btn-primary">Get started</a>
          <a href="#demo" className="btn-outline">Watch demo ▶</a>
        </div>
        <div className="rating">★★★★★ 4.9 from 2,000 teams</div>
      </div>
      <img src="/hero.png" alt="Dashboard preview" className="rounded-2xl shadow-xl" />
    </section>
  );
}
