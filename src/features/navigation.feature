Feature: Navigation
  As a reader
  I want to move between views
  So that I can browse, add, and manage my books

  Scenario: Open catalog from start page
    Given I open Läslistan
    Then I see the catalog intro text

  Scenario: Navigate to add book view
    Given I open Läslistan
    When I click the "Lägg till bok" navigation link
    Then I see the add book form

  Scenario: Navigate to my books view
    Given I open Läslistan
    When I click the "Mina böcker" navigation link
    Then I see the empty favorites message

  Scenario: Return to catalog from my books
    Given I open Läslistan
    When I click the "Mina böcker" navigation link
    And I click the "Katalog" navigation link
    Then I see the catalog intro text
