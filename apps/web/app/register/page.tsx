export default function RegisterPage() {
  return (
    <main
      style={{
        minHeight: "100vh",
        background: "#09090B",
        color: "#FAFAFA",
        display: "grid",
        placeItems: "center",
        padding: 24,
        fontFamily: "Inter, Verdana, sans-serif",
      }}
    >
      <section style={{ width: "100%", maxWidth: 460 }}>
        <p style={{ color: "#06B6D4", fontSize: 13, marginBottom: 12 }}>AlgoX AI</p>
        <h1 style={{ fontSize: 28, marginBottom: 8 }}>Create account</h1>
        <p style={{ color: "#A1A1AA", marginBottom: 24 }}>
          Start with paper trading under your tenant workspace.
        </p>
        <form style={{ display: "grid", gap: 16 }}>
          <input name="full_name" placeholder="Full name" style={fieldStyle} />
          <input name="email" type="email" placeholder="Email" style={fieldStyle} />
          <input name="tenant_id" placeholder="Tenant ID" style={fieldStyle} />
          <input name="password" type="password" placeholder="Password" style={fieldStyle} />
          <button type="submit" style={buttonStyle}>
            Create account
          </button>
        </form>
      </section>
    </main>
  );
}

const fieldStyle = {
  minHeight: 44,
  borderRadius: 8,
  border: "1px solid #27272A",
  padding: 12,
};

const buttonStyle = {
  minHeight: 44,
  borderRadius: 8,
  border: 0,
  background: "#2563EB",
  color: "white",
  fontWeight: 600,
};

