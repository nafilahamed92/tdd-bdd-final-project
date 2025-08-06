Feature: Product Management

  Scenario: List all products
    Given the system has sample products loaded
    When I request all products
    Then I should receive a list of products

  Scenario: Search by category
    Given the system has sample products loaded
    When I search products by category "Electronics"
    Then I should receive only products in category "Electronics"
