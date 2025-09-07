import pytest
from playwright.sync_api import Page, expect


@pytest.mark.accessibility
class TestAccessibilityAudit:

    @pytest.mark.inventory
    def test_inventory_page_is_accessible_to_screen_readers(self, logged_in_page: Page):
        products_title_locator = logged_in_page.locator('.header_secondary_container .title')
        products_title_handle = products_title_locator.element_handle()
        products_snapshot = logged_in_page.accessibility.snapshot(
            interesting_only=False,
            root=products_title_handle
        )
        assert products_snapshot.get('role') != 'heading', "El título 'Products' no debería tener un rol de encabezado."

    @pytest.mark.inventory
    def test_cart_link_is_not_accessible(self, logged_in_page: Page):
        cart_link_locator = logged_in_page.locator('a.shopping_cart_link')
        cart_link_handle = cart_link_locator.element_handle()
        cart_link_snapshot = logged_in_page.accessibility.snapshot(
            interesting_only=False,
            root=cart_link_handle
        )
        assert cart_link_snapshot['name'] == '', "El enlace del carrito ya tiene un nombre accesible."

    @pytest.mark.login
    def test_login_page_keyboard_navigation(self, page: Page):
        page.goto("https://www.saucedemo.com/")

        page.keyboard.press("Tab")
        expect(page.locator("#user-name")).to_be_focused()

        page.keyboard.press("Tab")
        expect(page.locator("#password")).to_be_focused()

        page.keyboard.press("Tab")
        expect(page.locator("#login-button")).to_be_focused()

    @pytest.mark.accessibility
    def test_inventory_page_is_accessible_to_screen_readers(self,logged_in_page: Page):
        products_title_locator = logged_in_page.locator('.header_secondary_container .title')
        expect(products_title_locator).to_be_visible()
        expect(products_title_locator).to_have_text('Products')
        products_title_handle = products_title_locator.element_handle()
        products_snapshot = logged_in_page.accessibility.snapshot(
            interesting_only=False,
            root=products_title_handle
        )
        assert products_snapshot.get('role') != 'heading', "El título 'Products' no debería tener un rol de encabezado."

    @pytest.mark.accessibility
    def test_cart_link_is_not_accessible(self,logged_in_page: Page):
        cart_link_locator = logged_in_page.locator('a.shopping_cart_link')
        cart_link_handle = cart_link_locator.element_handle()
        cart_link_snapshot = logged_in_page.accessibility.snapshot(interesting_only=False, root=cart_link_handle)
        assert cart_link_snapshot['role'] in ['link', 'generic']
        assert cart_link_snapshot['name'] == '', "El enlace del carrito ya tiene un nombre accesible."

    @pytest.mark.wcag
    @pytest.mark.images
    def test_all_images_have_alt_text(self, logged_in_page: Page):
        product_images = logged_in_page.locator('.inventory_item_img img')
        count = product_images.count()
        assert count > 0, "No se encontraron imágenes de productos para verificar."

        for i in range(count):
            image_alt = product_images.nth(i).get_attribute('alt')
            assert image_alt is not None and image_alt.strip() != '', f"La imagen del producto en la posición {i} no tiene un texto alternativo."

    @pytest.mark.wcag
    @pytest.mark.buttons
    def test_add_to_cart_buttons_have_accessible_names(self, logged_in_page: Page):
        add_to_cart_buttons = logged_in_page.locator('button.btn_inventory')
        count = add_to_cart_buttons.count()

        for i in range(count):
            button_locator = add_to_cart_buttons.nth(i)
            button_text = button_locator.text_content().strip()
            button_handle = button_locator.element_handle()
            button_snapshot = logged_in_page.accessibility.snapshot(root=button_handle)
            assert button_snapshot[
                       'name'] == button_text, f"El botón 'Add to cart' en la posición {i} tiene un nombre accesible incorrecto."
    @pytest.mark.wcag
    @pytest.mark.form_validation
    def test_login_error_message_is_descriptive(self, page: Page):
        page.goto("https://www.saucedemo.com/")
        page.fill("input#user-name", "usuario_incorrecto")
        page.fill("input#password", "password_incorrecto")
        page.click("input#login-button")

        error_message = page.locator('h3[data-test="error"]')
        expect(error_message).to_be_visible()
        assert "Username and password do not match" in error_message.text_content(), "El mensaje de error no es descriptivo."