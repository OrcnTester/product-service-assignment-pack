Feature: The product service back-end
  As a Product Manager
  I need a RESTful catalog service
  So that I can keep track of all my products

  Background:
    Given the following products
      | name    | description      | price | available | category     |
      | Widget  | A basic widget   | 9.99  | true      | TOOLS        |
      | Gadget  | A cool gadget    | 19.99 | false     | ELECTRONICS  |
      | Snack   | Tasty snack      | 2.50  | true      | FOOD         |

  Scenario: Reading a Product
    When I request a product by name "Widget"
    Then I should receive a successful response
    And I should see "Widget" in the results

  Scenario: Updating a Product
    When I request a product by name "Gadget"
    And I update the product to be available
    Then I should receive a successful response
    And I should see "true" in the product details

  Scenario: Deleting a Product
    When I request a product by name "Snack"
    And I delete the product
    Then I should receive a successful response
    And I should not see "Snack" in the results

  Scenario: Listing all Products
    When I list all products
    Then I should receive a successful response
    And I should see "Widget" in the results
    And I should see "Gadget" in the results

  Scenario: Search by Category
    When I search for products in category "TOOLS"
    Then I should receive a successful response
    And I should see "Widget" in the results
    And I should not see "Gadget" in the results

  Scenario: Search by Availability
    When I search for products with availability "true"
    Then I should receive a successful response
    And I should see "Widget" in the results
    And I should not see "Gadget" in the results

  Scenario: Search by Name
    When I search for products by name "Gadget"
    Then I should receive a successful response
    And I should see "Gadget" in the results
