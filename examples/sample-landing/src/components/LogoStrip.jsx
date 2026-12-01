const logos = ["acme", "globex", "initech", "umbrella", "hooli", "stark"];

export default function LogoStrip() {
  return (
    <section className="h-30 flex items-center justify-around grayscale">
      {logos.map((l) => <img key={l} src={`/logos/${l}.svg`} alt={l} className="h-8" />)}
    </section>
  );
}
