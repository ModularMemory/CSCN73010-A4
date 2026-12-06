Feature: Movie Ticket Booking
Scenario: Successful booking
Given a movie has 20 seats
And a customer is 25 years old
When 2 tickets are booked
Then booking succeeds
And 18 seats remain available

Feature: Movie Ticket Booking
Scenario: Successful booking
Given a movie has 20 seats
And a customer is 20 years old
When 5 tickets are booked
Then booking succeeds
And 15 seats remain available

Feature: Movie Ticket Booking
Scenario: Underage customer
Given a movie has 20 seats
And a customer is 10 years old
When 1 ticket is booked
Then booking fails
And 20 seats remain available

Feature: Movie Ticket Booking
Scenario: Invalid ticket quantity
Given a movie has 20 seats
And a customer is 25 years old
When 0 tickets are booked
Then booking fails
And 20 seats remain available

Feature: Movie Ticket Booking
Scenario: Invalid ticket quantity
Given a movie has 20 seats
And a customer is 25 years old
When -1 tickets are booked
Then booking fails
And 20 seats remain available

Feature: Movie Ticket Booking
Scenario: Insufficient seats 
Given a movie has 2 seats
And a customer is 25 years old
When 3 tickets are booked
Then booking fails
And 2 seats remain available

Feature: Movie Ticket Booking
Scenario: Sold out movie
Given a movie has 0 seats
And a customer is 25 years old
When 1 ticket is booked
Then booking fails
And 0 seats remain available
