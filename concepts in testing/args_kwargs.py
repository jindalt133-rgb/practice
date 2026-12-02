def report(test_name, *tags, **metadata):
    print(f"-------{test_name}--------")
    print(f"tag: {tags}")
    for key, value in metadata.items():
        print(f"{key}:{value}")

report("test_checkout", "smoke","sanity", "regression", duration=4.2, browser= "chrome" , retries=1 )


# class ElementNotClickable(Exception):
#     """Custom exception so test reports show a meaningful name."""
#     pass

# def safe_click(driver, locator, retries=3):
#     for attempt in range(1, retries + 1):
#         try:
#             element = driver.find_element(*locator)
#             element.click()
#             print(f"clicked on attempt {attempt}")
#             return
#         except (TimeoutException, ElementClickInterceptedException) as e:
#             print(f"attempt {attempt} failed: {type(e).__name__}")
#         except Exception as e:
#             # Unknown error — don't swallow; re-raise with context
#             raise ElementNotClickable(f"unexpected error: {e}") from e
#         finally:
#             print(f"  (attempt {attempt} cleanup done)")

#     raise ElementNotClickable(f"failed to click {locator} after {retries} tries")




