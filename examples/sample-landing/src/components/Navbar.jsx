export default function Navbar() {
  return (
    <header className="sticky top-0 z-40 h-16 flex items-center justify-between px-6 bg-white/80 backdrop-blur">
      <img src="/logo.svg" alt="Acme" className="h-6" />
      <nav className="flex gap-6">
        <a href="#home">Home</a>
        <a href="#pricing">Pricing</a>
        <a href="#docs">Docs</a>
      </nav>
      <a href="/signup" className="btn-primary">Sign up</a>
    </header>
  );
}
