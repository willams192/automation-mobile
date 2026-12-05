from appium.webdriver.common.appiumby import AppiumBy
from pages.basePage import BasePage


class CorridaPage(BasePage):
    
    DESTINO = (
        AppiumBy.ID, 
        "com.taxis99:id/oc_home_destination_where_to_ll_b"
    )
    DESTINO_INPUT = (
        AppiumBy.ACCESSIBILITY_ID, 
        "Para onde vamos?"
    )
    DESTINO_SELECT = (
        AppiumBy.ANDROID_UIAUTOMATOR, 
        'new UiSelector().resourceId("com.taxis99:id/layout_item").instance(1)'
    )
    CONFIRMAR_DESTINO = (
        AppiumBy.ID, 
        "com.taxis99:id/br_normal_confirm_btn_ll"
    )
    NAVI_CONTAINER_CORRIDA = (
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().resourceId("com.taxis99:id/navi_container").instance(0)'
    )
    
    DESTINO_NOT_FOUND = (
        AppiumBy.ID,
        "com.taxis99:id/text_error_title"
    )
    
    def open_corrida_page(self):
        self.click_element(*self.NAVI_CONTAINER_CORRIDA)
    
    def selecionar_destino(self):
        self.click_element(*self.DESTINO)
        
    def inserir_destino(self, destino):
        self.send_keys_to_element(*self.DESTINO_INPUT, keys=destino)
    
    def confirmar_destino(self):
        self.click_element(*self.DESTINO_SELECT)
    
    def get_btn_solicitar_pop(self):
        return self.wait_for_element(*self.CONFIRMAR_DESTINO)
    
    def get_destino(self):
        return self.wait_for_element(*self.DESTINO_INPUT).text
    
    def get_destino_not_found(self):
        return self.wait_for_element(*self.DESTINO_NOT_FOUND)