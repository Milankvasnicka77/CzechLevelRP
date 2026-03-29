# CzechLevelRP

A FastHTML web application with Vercel Speed Insights integration for monitoring Core Web Vitals.

## Features

- Built with [FastHTML](https://fastht.ml/) - A modern Python web framework
- Integrated with [Vercel Speed Insights](https://vercel.com/docs/speed-insights) for real-time performance monitoring
- Tracks Core Web Vitals metrics:
  - Largest Contentful Paint (LCP)
  - First Input Delay (FID)
  - Cumulative Layout Shift (CLS)
  - Time to First Byte (TTFB)

## Prerequisites

- Python 3.11 or higher
- pip (Python package manager)

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running Locally

Start the development server:
```bash
python main.py
```

The application will be available at `http://localhost:5001`

## Deployment

This project is configured for deployment on Vercel:

1. Push your code to a Git repository (GitHub, GitLab, or Bitbucket)
2. Import the repository in your [Vercel Dashboard](https://vercel.com/dashboard)
3. Enable Speed Insights in your project settings
4. Deploy!

## Speed Insights Configuration

Vercel Speed Insights is configured in `main.py` using the HTML/JavaScript integration method. The scripts are automatically injected into every page:

```python
hdrs=(
    # Initialize Speed Insights
    Script("""
window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
    """),
    # Load Speed Insights script
    Script(src="/_vercel/speed-insights/script.js", defer=True),
)
```

### Viewing Speed Insights Data

1. Navigate to your project in the Vercel Dashboard
2. Click on the "Speed Insights" tab
3. View real-time performance metrics and Core Web Vitals scores

## Project Structure

```
.
├── main.py              # Main FastHTML application
├── requirements.txt     # Python dependencies
├── runtime.txt          # Python version specification
├── vercel.json          # Vercel deployment configuration
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Learn More

- [FastHTML Documentation](https://docs.fastht.ml/)
- [Vercel Speed Insights Documentation](https://vercel.com/docs/speed-insights)
- [Web Vitals](https://web.dev/vitals/)
