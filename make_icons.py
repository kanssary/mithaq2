#!/usr/bin/env python3
# Generate simple SVG icons for PWA
svg_192 = '''<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1A4731"/>
      <stop offset="100%" style="stop-color:#0A1F15"/>
    </linearGradient>
    <linearGradient id="gold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#E8C97A"/>
      <stop offset="100%" style="stop-color:#C9A84C"/>
    </linearGradient>
  </defs>
  <rect width="192" height="192" rx="40" fill="url(#bg)"/>
  <circle cx="96" cy="82" r="32" fill="none" stroke="url(#gold)" stroke-width="3"/>
  <path d="M80 82 Q96 60 112 82 Q96 104 80 82Z" fill="url(#gold)" opacity="0.8"/>
  <rect x="88" y="114" width="16" height="20" rx="3" fill="url(#gold)"/>
  <rect x="70" y="134" width="52" height="6" rx="3" fill="url(#gold)" opacity="0.6"/>
  <text x="96" y="165" text-anchor="middle" font-family="Arial" font-size="14" fill="#C9A84C" font-weight="bold">الساقي</text>
</svg>'''

with open('/home/claude/saqi-app/icon-192.svg', 'w') as f:
    f.write(svg_192)

print("SVG icon created")
