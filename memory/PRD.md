# Trident Enterprise — Product Requirements Document

## Original Problem Statement
Build a premium, modern, highly professional Plastic Granules Manufacturing Company Website for Trident Enterprise (B2B Plastic Raw Material Supplier). Theme: Corporate, Industrial, Premium, Elegant, Trustworthy. Color palette: Deep Blue, Silver, White, Dark Gray. Pages: Home, About Us, Contact Us, Admin Panel. Content stored in JSON files, manageable via admin panel.

## Stack & Architecture
- **Frontend**: React 19 + React Router + Framer Motion + Tailwind + lucide-react + react-icons
- **Backend**: FastAPI + Motor (MongoDB) + JWT (PyJWT) + bcrypt
- **Content storage**: JSON files in `/app/backend/data/` (content, products, settings, testimonials, faq)
- **Inquiries**: MongoDB `inquiries` collection
- **Auth**: JWT with cookie + Bearer (localStorage) fallback

## User Personas
- **Procurement managers / OEMs** browsing for HDPE/LDPE/PP/ABS/PVC granule suppliers
- **Export buyers** evaluating B2B vendors
- **Site admin** managing content & inquiries

## Core Requirements (Static)
- Premium hero with industrial visuals & animated counters
- 7-product catalog with images, features, industries, quality info
- Why Choose Us, Industries Served, Testimonials, FAQ, Final CTA
- Sticky glass header, dark premium footer with certifications
- WhatsApp floating button, scroll-to-top
- Contact form → MongoDB; Google Map embed
- Admin: JWT login, JSON editor for all content files, inquiry management

## What's Been Implemented (2026-02)
- ✅ Backend: full API (auth, content GET/PUT, inquiries CRUD), admin seeding, bcrypt hashing
- ✅ Backend: 19/19 pytest backend tests passing
- ✅ Frontend: Home, About, Products catalog, Contact, AdminLogin, AdminDashboard pages
- ✅ Frontend: Header sticky with mobile menu, premium footer, WhatsApp & scroll-top floats
- ✅ Frontend: Animated counters, FAQ accordion, testimonial cards, industries hover transform
- ✅ Frontend: Contact form posts to API and shows success
- ✅ Admin: JSON editor with dirty state + save success/error feedback, inquiries list with delete
- ✅ Custom Trident SVG logo
- ✅ All e2e flows verified by testing_agent_v3 (100% pass)

## Test Credentials
- Admin: `admin@tridententerprise.com` / `Admin@123`

## Backlog (P0 / P1 / P2)
- **P1**: Brochure PDF upload & download (currently links to `/brochure-trident.pdf` 404)
- **P1**: Resend email integration for inquiry notifications (user has no key yet)
- **P1**: Image upload for products (currently single shared pellet image)
- **P2**: Per-product detail pages with SEO slugs
- **P2**: Multi-language (EN / DE / AR) for export markets
- **P2**: Brute force lockout on admin login

## Next Tasks (after user review)
1. Generate proper Trident logo via Gemini Nano Banana (deferred to keep first iteration fast)
2. Add brochure PDF + admin uploader
3. Email notification for new inquiries (when Resend key provided)
