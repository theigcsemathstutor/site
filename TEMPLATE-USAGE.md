# Default Page Template - Usage Guide

## File Location
`_page-template-default.html`

## Purpose
This is the official page template for TheIGCSEMathsTutor.com. Use it when creating any new page to ensure consistent styling across the entire site.

## What's Included

### ✅ Complete Styling
- All fonts (Poppins: 500, 600, 700 weights)
- Site header with logo and contact info
- Desktop navigation menu with dropdowns
- Mobile hamburger navigation
- Footer with useful info section
- All CSS for consistent look

### ✅ SEO-Ready Structure
- Proper meta tags (update for each page)
- Canonical URL (update for each page)
- Google-friendly title format
- Schema markup ready

## How to Use

### Creating a New Page

1. **Copy the template:**
   ```bash
   cp _page-template-default.html your-new-page.html
   ```

2. **Update meta tags (in `<head>`):**
   ```html
   <title>Your Page Title | IGCSE Maths Tutor</title>
   <meta name="description" content="Your description (≤155 characters)">
   <link rel="canonical" href="https://theigcsemathstutor.com/your-page-url">
   ```

3. **Add your content:**
   - Find the section marked: `<!-- YOUR PAGE CONTENT GOES HERE -->`
   - Replace the placeholder content with your page content
   - Keep the max-width: 1200px container for consistency

4. **Add page-specific CSS (if needed):**
   - Add custom styles in the section marked: `/* PAGE-SPECIFIC STYLES */`
   - This keeps page-specific CSS separate from site-wide CSS

### Important: What NOT to Change

❌ **Do NOT modify:**
- Font-face declarations
- Header HTML structure
- Navigation menu structure (desktop or mobile)
- Footer HTML structure
- Any CSS before the `/* PAGE-SPECIFIC STYLES */` section

✅ **DO modify:**
- Meta tags (title, description, canonical)
- Page content between the marked sections
- Page-specific CSS in the designated area

## SEO Guidelines

### Title Format
```
Topic Name | IGCSE Maths Tutor
```
- Keep ≤60 characters
- Include target keyword
- End with brand name

### Description Format
```
Clear description of page content including target keywords and benefit to user.
```
- Keep ≤155 characters
- Include target keyword naturally
- Mention specific value (examples, guides, etc.)

### URL Format
```
https://theigcsemathstutor.com/topic-name
```
- Use kebab-case (hyphens, not underscores)
- Keep short and descriptive
- No .html extension (handled by Netlify)

## Adding to Site

### After creating a new page:

1. **Add to navigation menu** (if applicable):
   - Update navigation in ALL existing pages
   - Update mobile navigation too
   - Test dropdown menus work

2. **Add to sitemap.xml:**
   ```xml
   <url>
     <loc>https://theigcsemathstutor.com/your-page</loc>
     <lastmod>YYYY-MM-DD</lastmod>
     <changefreq>monthly</changefreq>
     <priority>0.7</priority>
   </url>
   ```

3. **Update redirect rules** (if needed):
   - Add to `_redirects` file for any URL variations

## Current Site Structure

```
Homepage
├── About Me
│   ├── About Me and Fees
│   └── How My Tuition Works
├── Contact (anchor on homepage)
├── IGCSE Topics (landing page + dropdown)
│   ├── Number (4 topics)
│   ├── Algebra (8 topics)
│   ├── Geometry (4 topics)
│   └── Statistics (2 topics)
├── Past Paper Library
└── Helpful Information
    ├── IGCSE Cambridge vs Edexcel
    ├── Why You Need an IGCSE Tutor
    ├── Can AI Replace an IGCSE Tutor?
    ├── Questions to Ask a Tutor
    ├── What Is a Good IGCSE Grade?
    ├── Online vs In-Person Tuition
    ├── IGCSE for Homeschool
    ├── Exam Dates 2026
    └── What Comes After IGCSE?
```

## Color Palette

```css
Primary Navy:     #1C244B
Secondary Navy:   #324A6D
Accent Orange:    #F59E0B
Accent Green:     #25D366 (WhatsApp)
Light Gray:       #F3F4F6
Border Gray:      #E5E7EB
Link Blue:        #0073aa
```

## Typography

- **Font Family:** Poppins
- **Body:** 18px, weight 500
- **Headings:** weight 600-700
- **Navigation:** 18px, weight 500

## Responsive Breakpoints

- **Mobile:** ≤767px
- **Tablet:** 768px - 1023px
- **Desktop:** ≥1024px

## Questions?

If you're unsure about something, refer to existing pages:
- `about-me-and-fees.html` - Standard page layout
- `igcse-topics.html` - Landing page with card grid
- `igcse-past-papers.html` - Complex interactive page

---

**Last Updated:** 2026-10-20
**Template Version:** 1.0
