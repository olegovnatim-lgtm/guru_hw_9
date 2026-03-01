from pygments.lexers import resource
from selene import have, command
from selene.support.shared import browser

import utils


class RegistrationPage:
    def __init__(self):
        self.first_name = browser.element('#firstName')
        self.last_name = browser.element('#lastName')
        self.email = browser.element('#userEmail')
        self.state = browser.element('#state')
        self.femail_gender = browser.element('[for="gender-radio-2"]')
        self.number = browser.element('#userNumber')
        self.subject = browser.element('#subjectsInput')
        self.reading_hobbie = browser.element('[for="hobbies-checkbox-2"]')
        self.upload = browser.element('#uploadPicture')
        self.address = browser.element('#currentAddress')
        self.city = browser.element('#city')

    def open(self):
        browser.open('/automation-practice-form')
        browser.all('[id^=google_ads][id$=container__]').with_(timeout=10).wait_until(
            have.size_greater_than_or_equal(3)
        )
        browser.all('[id^=google_ads][id$=container__]').perform(command.js.remove)

    def fill_first_name(self, value):
        self.first_name.type(value)

    def fill_last_name(self, value):
        self.last_name.type(value)

    def fill_email(self, value):
        self.email.type(value)

    def click_femail_gender(self):
        self.femail_gender.click()

    def fill_number(self, value):
        self.number.type(value)

    def fill_date_of_birth(self, year, month, day):
        browser.element('#dateOfBirthInput').click()
        browser.element('.react-datepicker__month-select').type(month)
        browser.element('.react-datepicker__year-select').type(year)
        browser.element(
            f'.react-datepicker__day--0{day}:not(.react-datepicker__day--outside-month)'
        ).click()
        return self

    def fill_subject(self, value):
        self.subject.type(value).press_enter()

    def click_reading_hobbie(self):
        self.reading_hobbie.click()

    def upload_picture(self, value):
        self.upload.set_value(utils.path(value))

    def fill_address(self, value):
        self.address.type(value)

    def fill_state(self, value):
        browser.element('#react-select-3-input').type(value)
        browser.element('[id^="react-select-3-option-"]').click()

    def fill_city(self, value):
        browser.element('#react-select-4-input').type(value)
        browser.element('[id^="react-select-4-option-"]').click()

    def click_submit(self):
        browser.element('#submit').click()

    def should_registered_user_with(self, full_name, email, gender, number, date_of_birth, subject, hobbie, picture, address, state_and_city):
        browser.element('.table').all('td').even.should(
            have.exact_texts(
                full_name,
                email,
                gender,
                number,
                date_of_birth,
                subject,
                hobbie,
                picture,
                address,
                state_and_city,
            )
        )
        return self