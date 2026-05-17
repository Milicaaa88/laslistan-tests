Feature: Catalog
  As a reader
  I want to browse books and mark favorites
  So that I can build my reading list

  Scenario: Catalog shows initial books
    Given I am on the catalog page
    Then the book "Ormar på ett plan: En Python-berättelse" is visible in the catalog
    And the book "The Pragmatic Procrastinator" is visible in the catalog

  Scenario: Mark a book as favorite
    Given I am on the catalog page
    When I favorite the book "Ormar på ett plan: En Python-berättelse" in the catalog
    Then the book "Ormar på ett plan: En Python-berättelse" is marked as favorite in the catalog

  Scenario: Remove a favorite mark in the catalog
    Given I am on the catalog page
    When I favorite the book "The Pragmatic Procrastinator" in the catalog
    And I unfavorite the book "The Pragmatic Procrastinator" in the catalog
    Then the book "The Pragmatic Procrastinator" is not marked as favorite in the catalog
