Feature: Add book
  As a reader
  I want to add new books
  So that I can save books I want to read

  Scenario: Add a new book to the catalog
    Given I open Läslistan
    When I click the "Lägg till bok" navigation link
    And I add a book with title "Min testbok" and author "Testförfattare"
    And I click the "Katalog" navigation link
    Then the book "Min testbok" is visible in the catalog

