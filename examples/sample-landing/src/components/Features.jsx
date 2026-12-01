import { motion } from "framer-motion";
import Icon from "./Icon";
import { features } from "../data/features";

export default function Features() {
  return (
    <section className="bg-gray-50 py-24 max-w-[1200px] mx-auto">
      <motion.div
        initial={{ opacity: 0, y: 24 }}
        whileInView={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.6, ease: "easeOut" }}
      >
        <span className="eyebrow">FEATURES</span>
        <h2 className="text-4xl">Everything your team needs</h2>
        <p>Plan, build and ship from one place.</p>
      </motion.div>
      <motion.div
        className="grid grid-cols-3 gap-6"
        initial="hidden"
        whileInView="show"
        viewport={{ amount: 0.2 }}
        variants={{ show: { transition: { staggerChildren: 0.1 } } }}
      >
        {features.map((f) => (
          <motion.article
            key={f.title}
            className="card"
            variants={{ hidden: { opacity: 0, y: 40 }, show: { opacity: 1, y: 0 } }}
          >
            <Icon name={f.icon} />
            <h3>{f.title}</h3>
            <p>{f.text}</p>
            <a href="#">Learn more →</a>
          </motion.article>
        ))}
      </motion.div>
      <a href="/features" className="btn-outline">See all features →</a>
    </section>
  );
}
