pub fn reverse(input: &str) -> String {
    let mut answer = String::new();

    for curr in input.chars().rev() {
        answer.push(curr);
    }
    answer
}
