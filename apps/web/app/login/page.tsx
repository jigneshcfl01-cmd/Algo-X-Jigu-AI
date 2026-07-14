export default function LoginPage() {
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
      <section style={{ width: "100%", maxWidth: 420 }}>
        <p style={{ color: "#06B6D4", fontSize: 13, marginBottom: 12 }}>AlgoX AI</p>
        <h1 style={{ fontSize: 28, marginBottom: 8 }}>Sign in</h1>
        <p style={{ color: "#A1A1AA", marginBottom: 24 }}>
          Access your white label trading workspace.
        </p>
        <form style={{ display: "grid", gap: 16 }}>
          <label style={{ display: "grid", gap: 8 }}>
            <span>Email</span>
            <input
              type="email"
              name="email"
              autoComplete="email"
              style={{ minHeight: 44, borderRadius: 8, border: "1px solid #27272A", padding: 12 }}
            />
          </label>
          <label style={{ display: "grid", gap: 8 }}>
            <span>Password</span>
            <input
              type="password"
              name="password"
              autoComplete="current-password"
              style={{ minHeight: 44, borderRadius: 8, border: "1px solid #27272A", padding: 12 }}
            />
          </label>
          <button
            type="submit"
            style={{
              minHeight: 44,
              borderRadius: 8,
              border: 0,
              background: "#2563EB",
              color: "white",
              fontWeight: 600,
            }}
          >
            Sign in
          </button>
        </form>
      </section>
    </main>
  );
}

