from drivers.booking_driver import BookingDriver

# Successful booking
def test_successful_booking():
    # Given
    driver = BookingDriver()
    driver.create_movie('The Batman', 20)
    driver.create_customer('John', 25)
    
    # When
    res = driver.book_tickets(1)

    # Then
    assert res['success']

def test_successful_booking_2():
    # Given
    driver = BookingDriver()
    driver.create_movie('The Batman', 20)
    driver.create_customer('Jane', 20)

    # When
    res = driver.book_tickets(5)

    # Then
    assert res['success']

# Underage customer
def test_underage_customer():
    # Given
    driver = BookingDriver()
    driver.create_movie('The Batman', 20)
    driver.create_customer('Tim', 10)

    # When
    res = driver.book_tickets(1)

    # Then
    assert not res['success']

# Invalid ticket quantity
def test_invalid_ticket_quantity():
    # Given
    driver = BookingDriver()
    driver.create_movie('The Batman', 20)
    driver.create_customer('John', 25)

    # When
    res = driver.book_tickets(0)

    # Then
    assert not res['success']

def test_invalid_ticket_quantity_2():
    # Given
    driver = BookingDriver()
    driver.create_movie('The Batman', 20)
    driver.create_customer('John', 25)

    # When
    res = driver.book_tickets(-1)

    # Then
    assert not res['success']

# Insufficient seats
def test_sold_out_movie():
    # Given
    driver = BookingDriver()
    driver.create_movie('The Batman', 0)
    driver.create_customer('John', 25)

    # When
    res = driver.book_tickets(1)

    # Then
    assert not res['success']

# Sold out movie
def test_insufficient_seats():
    # Given
    driver = BookingDriver()
    driver.create_movie('The Batman', 2)
    driver.create_customer('John', 25)

    # When
    res = driver.book_tickets(3)

    # Then
    assert not res['success']
