export const LINKS = {
  github: 'https://github.com/abdur-rehman-tech',
  linkedin: 'https://www.linkedin.com/in/muhamad-abdur-rehman-81777b366/',
  site: 'https://artechops.com',
  email: 'abdurrehmann54@gmail.com',
} as const

export const MAILTO = `mailto:${LINKS.email}`
export const MAILTO_BUSINESS = `mailto:${LINKS.email}?subject=${encodeURIComponent('Business enquiry')}`

/** Portrait canvas: every portrait asset shares this size so layers line up. */
export const PORTRAIT = { w: 1086, h: 1328 } as const

export const NAV_LINKS = [
  { label: 'Home', href: '#top' },
  { label: 'Message', href: '#message' },
  { label: 'Journey', href: '#journey' },
  { label: 'Experience', href: '#experience' },
  { label: 'Builds', href: '#builds' },
  { label: 'ARTechOps', href: '#artechops' },
  { label: 'Contact', href: '#contact' },
] as const

export type VisualKind = 'shield' | 'dashboard' | 'rack' | 'cloud' | 'k8s' | 'pipeline' | 'campus'

export interface Role {
  company: string
  role: string
  note?: string
  period: string
  visual: 'shield' | 'cloud' | 'k8s' | 'pipeline' | 'campus'
}

export const ROLES: Role[] = [
  { company: 'AIIT Solutions', role: 'DevSecOps Engineer', note: 'Promoted from DevOps Engineer', period: '2026 – now', visual: 'shield' },
  { company: 'Terapage (UK, remote)', role: 'Freelance Cloud Engineer, AWS', period: 'Mar – Apr 2026', visual: 'cloud' },
  { company: 'Moiz Tech Hub', role: 'DevOps Engineer, Kubernetes', period: 'Oct 2025 – Mar 2026', visual: 'k8s' },
  { company: 'SPS Inc', role: 'DevOps Intern', period: 'Jun – Sep 2025', visual: 'pipeline' },
  { company: 'Air University', role: 'BS Information Technology', period: 'Expected May 2028', visual: 'campus' },
]

export interface Build {
  title: string
  description: string
  tags: string[]
}

export const BUILDS: Build[] = [
  {
    title: 'Secure CI/CD DevSecOps pipeline',
    description: 'A GitHub Actions pipeline that builds, scans and ships a Laravel app in Docker on every push.',
    tags: ['GitHub Actions', 'Docker', 'Laravel'],
  },
  {
    title: 'Observability stack',
    description: 'Dashboards, logs and network detection in one place: Grafana fed by Loki and Promtail, with Suricata and Zeek alerts.',
    tags: ['Grafana', 'Loki', 'Promtail', 'Suricata', 'Zeek'],
  },
  {
    title: 'Suricata to MikroTik auto-block',
    description: 'Suricata alerts turn into MikroTik firewall rules that block the offending IP automatically.',
    tags: ['Suricata', 'MikroTik', 'Automation'],
  },
  {
    title: 'Active Directory + Hyper-V lab',
    description: 'A Windows Server domain with Active Directory, group policy and role-based access, running on Hyper-V.',
    tags: ['Active Directory', 'Hyper-V', 'Windows Server'],
  },
]

export interface Chapter {
  num: string
  kicker: string
  title: string
  body: string
}

export const CHAPTERS: Chapter[] = [
  {
    num: '01',
    kicker: 'First server',
    title: 'The terminal becomes home',
    body: 'Linux server administration and on-premises setup: users, services, firewalls and backups, one SSH session at a time.',
  },
  {
    num: '02',
    kicker: 'First pipeline',
    title: 'Push, build, deploy',
    body: 'SPS Inc, 2025. Jenkins, Docker and Kubernetes wired into a CI/CD pipeline that ships on every push.',
  },
  {
    num: '03',
    kicker: 'First incident',
    title: 'A network nobody was watching',
    body: 'AIIT Solutions, 2026. An internal VPC with no intrusion detection. Suricata and Zeek went in across 8 servers and the anomalies became visible.',
  },
  {
    num: '04',
    kicker: 'ARTechOps founded',
    title: 'Infrastructure, delivered remotely',
    body: 'An IT infrastructure and DevOps consultancy: servers, networks, CI/CD and security for teams that need it done properly.',
  },
]

export const STACK = [
  'AWS', 'Kubernetes', 'Docker', 'GitHub Actions', 'Linux', 'Nginx',
  'Grafana', 'Loki', 'Suricata', 'MikroTik', 'Cloudflare', 'Laravel',
] as const

export const SERVICES = ['Servers', 'Networks', 'CI/CD', 'Security'] as const
