
from appium.webdriver.common.appiumby import AppiumBy
from pages.basePage import BasePage


class FoodPage(BasePage):

    NAVI_CONTAINER_FOOD = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().resourceId("com.taxis99:id/navi_container").instance(1)'
    )

    FOOD_FIRST_SELECT_IMAGE = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().resourceId("com.taxis99:id/customer_iv_special_shop_image").instance(0)'
    )

    FAVOR_UNSELECTED = (
        AppiumBy.ID,
        "com.taxis99:id/customer_fl_business_favor_container"
    )

    FAVOR_SELECTED = (
        AppiumBy.ID,
        "com.taxis99:id/customer_custom_favor_loading"
    )

    RETURN = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().resourceId("com.taxis99:id/customer_iv_business_home_close")'
    )

    CART_ICON = (
        AppiumBy.ID,
        "com.taxis99:id/customer_cart_icon"
    )

    FAVORITES_TAB = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("Favoritos")'
    )

    FAVORITES_EMPTY = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().textContains("Adicione estabelecimentos")'
    )

    def open_food_page(self):
        self.click_element(*self.NAVI_CONTAINER_FOOD)
        self.wait_for_element(*self.FOOD_FIRST_SELECT_IMAGE)
    
    def open_restaurant(self):
        self.click_element(*self.FOOD_FIRST_SELECT_IMAGE)

    def click_favor_unselected(self):
        self.click_element(*self.FAVOR_UNSELECTED)

    def get_favor_unselected(self):
        return self.wait_for_element(*self.FAVOR_UNSELECTED)

    def check_favor_selected(self):
        try:
            return self.wait_for_element(*self.FAVOR_SELECTED)
        except:
            return self.wait_for_element(*self.FAVOR_UNSELECTED)

    def get_favor_selected(self):
        return self.wait_for_element(*self.FAVOR_SELECTED)

    def click_favor_selected(self):
        self.click_element(*self.FAVOR_UNSELECTED)

    def return_to_home(self):
        self.click_element(*self.RETURN)

    def return_back(self):
        self.driver.back()

    def open_favorites(self):
        self.click_element(*self.CART_ICON)

        self.wait_for_element(*self.FAVORITES_TAB)

        self.click_element(*self.FAVORITES_TAB)


    def check_favorites_empty(self):
        try:
            return self.wait_for_element(*self.FAVORITES_EMPTY)
        except:
            return False


    def clear_favorites(self):
        self.open_favorites()

        while not self.check_favorites_empty():

            self.click_element(*self.FAVOR_SELECTED)

        assert self.check_favorites_empty(), (
            "A lista de favoritos não foi esvaziada."
        )
        
        self.return_back()

