import time

from selene.support.conditions import have
from selene import browser
from pathlib import Path

from pages.registration_page import RegistrationPage


def test_guru_hw_5():
    registration_page = RegistrationPage()

    registration_page.open()

    registration_page.fill_first_name('Nastya')

    registration_page.fill_last_name('Timofeeva')

    registration_page.fill_email('test@test.ru')

    registration_page.click_femail_gender()

    registration_page.fill_number('7999852456')

    registration_page.fill_date_of_birth('2007', '03', '08')

    registration_page.fill_subject('Maths')

    registration_page.click_reading_hobbie()

    registration_page.upload_picture('test_file.pdf')

    registration_page.fill_address('Moscow')

    registration_page.fill_state('NCR')

    registration_page.fill_city('Delhi')

    registration_page.click_submit()

    registration_page.should_registered_user_with(
            'Nastya Timofeeva',
            'test@test.ru',
            'Female',
            '7999852456',
            '08 March,2007',
            'Maths',
            'Reading',
            'test_file.pdf',
            'Moscow',
            'NCR Delhi'
        )
