
from playwright.sync_api import sync_playwright


def scan_website(url):

    results = {
        "url": url,
        "title": "",
        "issues": [],
        "total_issues": 0
    }

    if not url.startswith(("http://", "https://")):
        results["error"] = "Please enter a valid website URL."
        return results

    try:
        with sync_playwright() as p:

            browser = p.chromium.launch(
                channel="msedge",
                headless=True
            )

            try:
                page = browser.new_page()

                page.goto(
                    url,
                    wait_until="domcontentloaded",
                    timeout=60000
                )

                results["title"] = page.title()

                # Load axe-core
                page.add_script_tag(
                    url="https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.3/axe.min.js"
                )

                # Run accessibility tests
                axe_results = page.evaluate("""
                    async () => {
                        return await axe.run(document, {
                            runOnly: {
                                type: "tag",
                                values: [
                                    "wcag2a",
                                    "wcag2aa",
                                    "wcag21a",
                                    "wcag21aa"
                                ]
                            }
                        });
                    }
                """)

                # Process detected violations
                for violation in axe_results["violations"]:

                    affected_elements = []

                    for node in violation["nodes"][:5]:

                        affected_elements.append({
                            "selector": ", ".join(node["target"]),
                            "html": node["html"],
                            "failure_summary": node.get(
                                "failureSummary", ""
                            )
                        })

                    results["issues"].append({
                        "id": violation["id"],
                        "type": violation["help"],
                        "impact": violation["impact"],
                        "description": violation["description"],
                        "help": violation["help"],
                        "help_url": violation["helpUrl"],
                        "affected_elements": len(violation["nodes"]),
                        "element_details": affected_elements
                    })

                results["total_issues"] = len(results["issues"])

            finally:
                browser.close()

    except Exception as e:
        results["error"] = str(e)

    return results
