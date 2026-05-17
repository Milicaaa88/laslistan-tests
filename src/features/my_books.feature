Feature: My books
  As a reader
  I want to see my favorite books in one place
  So that I can quickly find what I want to read

  Scenario: Favorite appears under my books
    Given I am on the catalog page
    When I favorite the book "Playwright: Click It Till You Make It" in the catalog
    And I click the "Mina böcker" navigation link
    Then I see the favorites heading
    And the book "Playwright: Click It Till You Make It" is listed under my books

  Scenario: Unfavorited book is removed from my books
    Given I am on the catalog page
    When I favorite the book "Agile Is a Feeling" in the catalog
    And I click the "Mina böcker" navigation link
    And I click the "Katalog" navigation link
    And I unfavorite the book "Agile Is a Feeling" in the catalog
    And I click the "Mina böcker" navigation link
    Then the book "Agile Is a Feeling" is not listed under my books
