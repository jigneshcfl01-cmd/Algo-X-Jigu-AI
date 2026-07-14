export type TenantPublicConfig = {
  tenant: {
    company_name: string;
    domain: string;
    language: string;
    timezone: string;
  };
  branding: {
    app_name: string;
    logo_url: string | null;
    primary_color: string;
    secondary_color: string;
    accent_color: string;
  };
  theme: {
    mode: string;
    font_family: string;
    radius: string;
  };
  feature_flags: Array<{
    name: string;
    enabled: boolean;
  }>;
};

export const defaultTenantConfig: TenantPublicConfig = {
  tenant: {
    company_name: "AlgoX AI",
    domain: "localhost",
    language: "en",
    timezone: "Asia/Kolkata",
  },
  branding: {
    app_name: "AlgoX AI",
    logo_url: null,
    primary_color: "#2563EB",
    secondary_color: "#06B6D4",
    accent_color: "#22C55E",
  },
  theme: {
    mode: "dark",
    font_family: "Inter",
    radius: "8px",
  },
  feature_flags: [
    { name: "paperTrading", enabled: true },
    { name: "realTrading", enabled: false },
  ],
};

