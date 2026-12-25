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
    description: 'Grafana dashboards on top of Loki and Promtail logs, with Suricata and Zeek alerts next to them.',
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
    title: 'Learning Linux',
    body: 'I started with on-premises Linux servers: users, services, firewalls and backups, mostly over SSH.',
  },
  {
    num: '02',
    kicker: 'First pipeline',
    title: 'Push, build, deploy',
    body: 'At SPS Inc in 2025 I wired Jenkins, Docker and Kubernetes into a CI/CD pipeline that deployed on every push.',
  },
  {
    num: '03',
    kicker: 'First security setup',
    title: 'A network nobody was watching',
    body: 'When I joined AIIT Solutions in 2026, the internal VPC had no intrusion detection. I put Suricata and Zeek on 8 servers so we could see unusual traffic.',
  },
  {
    num: '04',
    kicker: 'ARTechOps founded',
    title: 'My own consultancy',
    body: 'I founded ARTechOps to take on servers, networks, CI/CD and security work for other teams. All of it is remote.',
  },
]

export const STACK = [
  'AWS', 'Kubernetes', 'Docker', 'GitHub Actions', 'Linux', 'Nginx',
  'Grafana', 'Loki', 'Suricata', 'MikroTik', 'Cloudflare', 'Laravel',
] as const

export const SERVICES = ['Servers', 'Networks', 'CI/CD', 'Security'] as const
