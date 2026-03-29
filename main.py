from fasthtml.common import *

# Create FastHTML app
app, rt = fast_app(
    hdrs=(
        # Vercel Speed Insights - Initialize before script loads
        Script("""
window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
        """),
        # Vercel Speed Insights - Load script with defer
        Script(src="/_vercel/speed-insights/script.js", defer=True),
    )
)

@rt('/')
def get():
    return Titled("Czech Level RP",
        Div(
            H1("Welcome to Czech Level RP"),
            P("This is a FastHTML application with Vercel Speed Insights configured."),
            P("Speed Insights will track Core Web Vitals including:"),
            Ul(
                Li("Largest Contentful Paint (LCP)"),
                Li("First Input Delay (FID)"),
                Li("Cumulative Layout Shift (CLS)"),
                Li("Time to First Byte (TTFB)"),
            ),
            cls="container"
        )
    )

if __name__ == '__main__':
    serve()
