fn is_divisible_by_4(num: u64) -> bool {
    num % 4 == 0
}

fn is_divisible_by_100(num: u64) -> bool {
    num % 100 == 0
}

fn is_divisible_by_400(num: u64) -> bool {
    num % 400 == 0
}

pub fn is_leap_year(year: u64) -> bool {
    //todo!("true if {year} is a leap year")
    if !is_divisible_by_4(year) {
        false
    } else if is_divisible_by_100(year) && !is_divisible_by_400(year) {
        false
    } else {
        true
    }
}
