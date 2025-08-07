Feature: Product Management

  Scenario: Read a Product
    When I visit the "Home Page"
    And I set the "Name" to "Hat"
    And I press the "Search" button
    Then I should see the message "Success"
    When I copy the "Id" field
    And I press the "Clear" button
    And I paste the "Id"
    And I press the "Retrieve" button
    Then I should see the message "Success"
    And I should see "Hat" in the "Name" field
    And I should see "A red fedora" in the "Description" field
    And I should see "True" in the "Available" dropdown
    And I should see "Clothes" in the "Category" dropdown
    And I should see "59.95" in the "Price" field


Feature: Product Management
  As a user of the product service
  I want to be able to manage products
  So that I can keep track of inventory and availability

  Scenario: Create a new Product
    Given the Product service is running
    When I create a product with name "Laptop", category "Electronics", price "999.99", and availability "In Stock"
    Then the response status code should be 201
    And the response should contain "Laptop"

  Scenario: List all Products
    Given the Product service is running
    When I list all products
    Then the response status code should be 200
    And the response should contain a list of products

  Scenario: Read a Product
    Given the Product service is running
    And a Product exists with name "Laptop"
    When I retrieve the product by name
    Then the response status code should be 200
    And the response should contain "Laptop"

  Scenario: Delete a Product
    Given the Product service is running
    And a Product exists with name "Laptop"
    When I delete the product
    Then the response status code should be 204
