from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

@given('I am on "halaman_beranda"')
def step_impl(context):
    """Membuka browser dan navigasi ke halaman beranda"""
    context.driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )
    context.driver.get("http://127.0.0.1:8000/")
    time.sleep(3)

@then('I should see "Deteksi Emosi dari Komentar YouTube"')
def step_impl(context):
    """Verifikasi teks ada di halaman"""
    assert "Deteksi Emosi dari Komentar YouTube" in context.driver.page_source

@when('I fill in "{field_name}" with "{value}"')
def step_impl(context, field_name, value):
    """Mengisi input field dengan nilai tertentu"""
    elem = context.driver.find_element(By.NAME, field_name)
    elem.clear()
    elem.send_keys(value)
    time.sleep(1)

@then('the "{field_name}" field should contain "{expected_value}"')
def step_impl(context, field_name, expected_value):
    """Memverifikasi nilai di input field"""
    elem = context.driver.find_element(By.NAME, field_name)
    assert elem.get_attribute("value") == expected_value

@when('I press "Analisis"')
def step_impl(context):
    """Klik tombol Analisis"""
    button = context.driver.find_element(
        By.XPATH, 
        "//button[contains(text(), 'Analisis')]"
    )
    button.click()
    time.sleep(3)

@then('I should see "Hasil Analisis Emosi Komentar"')
def step_impl(context):
    """Verifikasi hasil analisis muncul"""
    assert "Hasil Analisis Emosi Komentar" in context.driver.page_source

@then('I should see "{text}" in the "{element_id}" element')
def step_impl(context, text, element_id):
    """Verifikasi teks di dalam elemen spesifik"""
    elem = context.driver.find_element(By.ID, element_id)
    assert text in elem.text

@then('the response should contain "Detail Emosi"')
def step_impl(context):
    """Verifikasi dan cleanup"""
    assert "Detail Emosi" in context.driver.page_source
    context.driver.quit()

@then('I should see "Distribusi Emosi Komentar"')
def step_impl(context):
    """Verifikasi distribusi emosi muncul"""
    assert "Distribusi Emosi Komentar" in context.driver.page_source

@then('I should see "Detail Emosi"')
def step_impl(context):
    """Verifikasi detail emosi dan tutup browser"""
    assert "Detail Emosi" in context.driver.page_source
    time.sleep(60)
    context.driver.quit(60)