from playwright.sync_api import Page, expect

def test_training_safety_notice(page: Page):
    page.route("**/api/**", lambda route: route.fulfill(status=503, json={"error":"Network disabled for isolated UI test"}))
    page.goto("http://127.0.0.1:8080/")
    expect(page.get_by_text("Never enter real credentials or personal information.", exact=False)).to_be_visible()
    expect(page.get_by_label("Practice alias")).to_have_attribute("autocomplete", "off")
    expect(page.locator("#timerToggle")).not_to_be_checked()
