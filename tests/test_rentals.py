import pytest
from playwright.sync_api import expect

from helpers import read_rental_machines


def test_rentals_page_lists_machines_with_pictures_and_descriptions(rentals):
    rentals.open()

    expect(rentals.machine_names).to_have_count(3)
    expect(rentals.machine_names.nth(0)).to_have_text("Excavator")
    expect(rentals.machine_names.nth(1)).to_have_text("Bulldozer")
    expect(rentals.machine_names.nth(2)).to_have_text("Crane")
    expect(rentals.machine_images).to_have_count(3)
    expect(rentals.machine_descriptions).to_have_count(3)
    for position in range(3):
        expect(rentals.machine_images.nth(position)).to_be_visible()
        expect(rentals.machine_descriptions.nth(position)).not_to_be_empty()


@pytest.mark.parametrize(
    "machine_name",
    read_rental_machines("rental_machines.csv"),
)
def test_clicking_rental_machine_opens_details_page(rentals, machine_name):
    rentals.open()
    rentals.open_machine(machine_name)

    expect(rentals.machine_name).to_contain_text(machine_name)
    expect(rentals.hourly_price).to_be_visible()
