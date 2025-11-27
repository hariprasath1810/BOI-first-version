import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'KYC Refresh & Remediation Copilot',
  description: 'AI-powered KYC case management system using Gemini 2.5 Flash',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
