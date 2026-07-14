export default function ForgotPasswordPage() {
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
        <h1 style={{ fontSize: 28, marginBottom: 8 }}>Reset password</h1>
        <p style={{ color: "#A1A1AA", marginBottom: 24 }}>
          Password reset delivery will be connected in a later notification phase.
        </p>
        <form style={{ display: "grid", gap: 16 }}>
          <input
            name="email"
            type="email"
            placeholder="Email"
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
            Continue
          </button>
        </form>
      </section>
    </main>
  );
}

