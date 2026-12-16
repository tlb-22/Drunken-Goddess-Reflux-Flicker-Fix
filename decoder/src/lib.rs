// A single fixed-size block. The page verifies each source range before using it.
use oozextract::Extractor;
use std::cell::RefCell;
thread_local! {static IO:RefCell<Box<[u8]>>=RefCell::new(vec![0;131072].into_boxed_slice());}
#[no_mangle]
pub extern "C" fn first_byte() -> usize {
    IO.with(|b| b.borrow().as_ptr() as usize)
}
#[no_mangle]
pub extern "C" fn decode(size: usize, plain: usize) -> usize {
    if size == 0 || size > 65536 || plain == 0 || plain > 65536 {
        return 0;
    }
    IO.with(|b| {
        let mut buf = b.borrow_mut();
        let (z, out) = buf.split_at_mut(65536);
        Extractor::new()
            .read_from_slice(&z[..size], &mut out[..plain])
            .unwrap_or(0)
    })
}
