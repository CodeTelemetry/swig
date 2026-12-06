use strict;
use warnings;
use Test::More tests => 10;
use pilot_dvl;

{
  package MyCb;
  use base 'pilot_dvl::Cb';
  our $count = 0;
  our $bad_self = 0;
  our $die_at = -1;
  sub run {
    my ($self, $i) = @_;
    ++$bad_self unless ref($self) && $self->isa('MyCb') && @_ == 2;
    die "pilot die at $i\n" if $i == $die_at;
    my @tmp = (7, 8, 9);
    ++$count;
    return (1, 2, 3, 4, 5);    # extra values a void director must discard
  }
  sub value {
    my ($self, $x) = @_;
    return 2 * $x;
  }
}

my $d = pilot_dvl::Driver->new();
my $cb = MyCb->new();
$d->set($cb);

my $rounds = 50;
my $per = 20000;
for my $r (1 .. $rounds) {
  $d->callVoid($per);
}
is($MyCb::count, $rounds * $per, "all $rounds x $per void director calls completed");
is($MyCb::bad_self, 0, 'every void call saw correct @_ (self + 1 arg)');

my @l = (1, 2, $d->callVoid(1000), 3);
is_deeply(\@l, [1, 2, 3], 'void wrapper adds nothing to caller list context (stack balanced)');

my @m = map { $d->callVoid(10); $_ } (10, 20, 30);
is_deeply(\@m, [10, 20, 30], 'void calls inside map leave outer stack intact');

my $n = 100000;
is($d->sumValue($n), $n * ($n - 1), 'non-void director return values intact over 100000 calls');

is($d->mixed(5000), 5000 * 4999, 'interleaved void and non-void director calls');

$MyCb::die_at = 3;
for my $k (1 .. 500) {
  eval { $d->callVoid(10) };
}
like($@, qr/pilot die at 3/, 'die in void director method propagates as Perl error');
$MyCb::die_at = -1;

my $before = $MyCb::count;
$d->callVoid(1000);
is($MyCb::count - $before, 1000, 'void calls still work after 500 director exceptions');

my @l2 = ('a', $d->callVoid(5), 'b', $d->sumValue(3), 'c');
is_deeply(\@l2, ['a', 'b', 6, 'c'], 'mixed list context after exceptions');

is($d->sumValue(1000), 1000 * 999, 'non-void still correct at end');
