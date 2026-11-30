# 1357. Apply Discount Every n Orders

[![LeetCode](https://img.shields.io/badge/LeetCode-1357-FFA116?logo=leetcode&logoColor=white)](https://leetcode.com/problems/apply-discount-every-n-orders/description/)
![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-ffc01e)

Implement a cashier that maps product IDs to prices and calculates each customer's bill. Every `n`th customer receives `discount` percent off the subtotal.

## Example 1

```text
Input
["Cashier","getBill","getBill","getBill","getBill","getBill","getBill","getBill"]
[[3,50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100]],[[1,2],[1,2]],[[3,7],[10,10]],[[1,2,3,4,5,6,7],[1,1,1,1,1,1,1]],[[4],[10]],[[7,3],[10,10]],[[7,5,3,1,6,4,2],[10,10,10,9,9,9,7]],[[2,3,5],[5,3,2]]]
Output
[null,500.0,4000.0,800.0,4000.0,4000.0,7350.0,2500.0]
```

**Explanation:** The 3rd and 6th customers receive a 50% discount, because they are the 3rd and 6th customers. The other customers pay their full subtotals.

## Constraints

- `1 <= n <= 10^4`
- `0 <= discount <= 100`
- `1 <= products.length <= 200`
- `prices.length == products.length`
- `1 <= products[i] <= 200`
- `1 <= prices[i] <= 1000`
- The elements in `products` are unique.
- `1 <= product.length <= products.length`
- `amount.length == product.length`
- `product[j]` exists in `products`.
- `1 <= amount[j] <= 1000`
- The elements of `product` are unique.
- At most `1000` calls will be made to `getBill`.
- Answers within `10^-5` of the actual value will be accepted.
