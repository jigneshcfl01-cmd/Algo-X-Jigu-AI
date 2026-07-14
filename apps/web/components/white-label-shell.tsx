import type { ReactNode } from "react";

import { defaultTenantConfig } from "../lib/tenant-config";

type WhiteLabelShellProps = {
  children: ReactNode;
};

export function WhiteLabelShell({ children }: WhiteLabelShellProps) {
  const config = defaultTenantConfig;

  return (
    <main
      style={{
        minHeight: "100vh",
        background: "#09090B",
        color: "#FAFAFA",
        fontFamily: `${config.theme.font_family}, Verdana, sans-serif`,
      }}
    >
      <header
        style={{
          minHeight: 64,
          display: "flex",
          alignItems: "center",
          justifyContent: "space-between",
          borderBottom: "1px solid #27272A",
          padding: "0 24px",
        }}
      >
        <strong style={{ color: config.branding.primary_color }}>{config.branding.app_name}</strong>
        <span style={{ color: "#A1A1AA", fontSize: 13 }}>{config.tenant.timezone}</span>
      </header>
      {children}
    </main>
  );
}

