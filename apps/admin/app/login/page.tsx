export default function AdminLoginPage() {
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
        <p style={{ color: "#F59E0B", fontSize: 13, marginBottom: 12 }}>AlgoX AI Admin</p>
        <h1 style={{ fontSize: 28, marginBottom: 8 }}>Admin sign in</h1>
        <p style={{ color: "#A1A1AA", marginBottom: 24 }}>
          Access tenant and platform administration.
        </p>
        <form style={{ display: "grid", gap: 16 }}>
          <input
            name="email"
            type="email"
            placeholder="Email"
            style={{ minHeight: 44, borderRadius: 8, border: "1px solid #27272A", padding: 12 }}
          />
          <input
            name="password"
            type="password"
            placeholder="Password"
            style={{ minHeight: 44, borderRadius: 8, border: "1px solid #27272A", padding: 12 }}
          />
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

