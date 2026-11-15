/**
 * Netlify Edge Function: Lowercase URL Redirect
 *
 * Automatically redirects any uppercase letters in URLs to lowercase
 * Examples:
 *   /About-Me → /about-me (301)
 *   /IGCSE-Topics → /igcse-topics (301)
 *   /about-me → /about-me (no redirect, continues)
 */

export default async (request, context) => {
  const url = new URL(request.url);
  const lowercase = url.pathname.toLowerCase();

  // Only redirect if pathname contains uppercase letters
  if (url.pathname !== lowercase) {
    const newUrl = `${url.origin}${lowercase}${url.search}${url.hash}`;

    return new Response(null, {
      status: 301,
      headers: {
        'Location': newUrl,
        'Cache-Control': 'public, max-age=31536000, immutable'
      }
    });
  }

  // No uppercase detected, continue to next function/page
  return context.next();
};

// Run this function on ALL paths
export const config = {
  path: "/*",
  // Exclude static assets for better performance (optional)
  excludedPath: [
    "/images/*",
    "/Past%20papers%20edexcel/*",
    "/Cambridge%20Past%20Papers/*",
    "/*.pdf",
    "/*.jpg",
    "/*.png",
    "/*.svg",
    "/*.woff2"
  ]
};
