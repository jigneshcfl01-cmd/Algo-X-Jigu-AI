import { WhiteLabelShell } from "../components/white-label-shell";

export default function HomePage() {
  return (
    <WhiteLabelShell>
      <section style={{ padding: 24 }}>
        <h1 style={{ fontSize: 28, marginBottom: 8 }}>Trading Workspace</h1>
        <p style={{ color: "#A1A1AA" }}>
          White-label tenant shell is ready. Trading modules begin in later phases.
        </p>
      </section>
    </WhiteLabelShell>
  );
}
